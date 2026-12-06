# Run locally using authorized administrator login and TOTP.
# Default = inspect only. -Publish requires explicit confirmation.
# Does NOT modify review checkmarks or bypass publication gates.
[CmdletBinding()]
param([switch]$Publish)

$ErrorActionPreference = 'Stop'
$base = 'https://tahamohamadi.ir/api/v1/admin'
$origin = 'https://tahamohamadi.ir'
$slugs = @(
  'parametric-curves','parametric-derivatives-length','polar-graphs','polar-area-and-length','space-curves',
  'ode-modeling','separable-odes','first-order-linear-odes','second-order-linear-odes','ode-systems-intro','euler-and-runge-kutta',
  'surface-parametrization','scalar-surface-integral','oriented-surface-flux','green-theorem-proof','stokes-divergence-proofs',
  'calculus-diagnostic-review','calculus-cumulative-exam','engineering-calculus-project','ml-calculus-project'
)
if ($slugs.Count -ne 20 -or @($slugs | Sort-Object -Unique).Count -ne 20) { throw 'Unexpected release scope' }
$session = New-Object Microsoft.PowerShell.Commands.WebRequestSession
$headers = @{ Origin = $origin; Referer = "$origin/admin/" }
function Api([string]$Path, [string]$Method = 'GET', $Body = $null) {
  $requestArgs = @{ Uri = "$base$Path"; Method = $Method; WebSession = $session; Headers = $headers; ErrorAction = 'Stop'; MaximumRedirection = 0 }
  if ($null -ne $Body) { $requestArgs.ContentType = 'application/json'; $requestArgs.Body = ($Body | ConvertTo-Json -Compress -Depth 10) }
  Invoke-RestMethod @requestArgs
}
function Refresh-Csrf {
  $token = (Api '/auth/csrf').csrfToken
  if (-not $token) { throw 'No CSRF token returned' }
  $headers['X-CSRFToken'] = $token
}
function Get-ExactContent([string]$Entity,[string]$Locale,[string]$Slug) {
  $matches = @()
  $page = 1
  do {
    $q = [uri]::EscapeDataString($Slug)
    $response = Api "/content/$($Entity)?locale=$Locale&q=$q&page=$page&pageSize=100"
    $matches += @($response.items | Where-Object { $_.slug -ceq $Slug -and $_.locale -ceq $Locale })
    $page++
  } while (($page-1)*100 -lt $response.total)
  return $matches
}
function Get-Course([string]$Locale) {
  $rows = @(Get-ExactContent 'course' $Locale 'calculus')
  if ($rows.Count -ne 1 -or $rows[0].status -ne 'published') { throw "Expected one published calculus course in $Locale" }
  return $rows[0]
}
function Get-Lesson([string]$Locale,[string]$Slug,[int]$CourseId) {
  $rows = @(Get-ExactContent 'lesson' $Locale $Slug)
  $matches = @()
  foreach ($row in $rows) {
    $detail = Api "/content/lesson/$($row.id)"
    if ($detail.fields.courseId -eq $CourseId) { $matches += $detail }
  }
  if ($matches.Count -ne 1) { throw "Ambiguous or missing lesson: $Locale/$Slug" }
  if ($matches[0].status -notin @('draft','published')) { throw "Unexpected lifecycle status for $Locale/$Slug" }
  return $matches[0]
}
$loggedIn = $false
try {
  Refresh-Csrf
  $credential = Get-Credential -Message 'Enter your authorized CMS administrator email and password'
  if (-not $credential) { throw 'Login cancelled' }
  $secureOtp = Read-Host 'Current administrator TOTP code (not a recovery code)' -AsSecureString
  $ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureOtp)
  try {
    $login = Api '/auth/login' 'POST' @{
      email = $credential.UserName
      password = $credential.GetNetworkCredential().Password
      otpToken = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
    }
  } finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr); Remove-Variable credential,secureOtp -ErrorAction SilentlyContinue }
  $loggedIn = $true
  if (-not $login.isStaff -or -not $login.otpVerified) { throw 'Admin OTP verification required' }
  Refresh-Csrf
  $faCourse = Get-Course 'fa'
  $enCourse = Get-Course 'en'
  $plan = @()
  foreach ($slug in $slugs) {
    $fa = Get-Lesson 'fa' $slug $faCourse.id
    $en = Get-Lesson 'en' $slug $enCourse.id
    $f = Api "/learning/lessons/$($fa.id)/learning"
    $e = Api "/learning/lessons/$($en.id)/learning"
    if ($f.twin.id -ne $en.id -or $e.twin.id -ne $fa.id -or $f.twin.locale -ne 'en' -or $e.twin.locale -ne 'fa') {
      throw "Invalid language pair for $slug"
    }
    $plan += [pscustomobject]@{ slug=$slug; faId=$fa.id; enId=$en.id; faStatus=$fa.status; enStatus=$en.status; faApproval=$fa.approvalState; enApproval=$en.approvalState }
  }
  $plan | Format-Table -AutoSize | Out-Host
  if (-not $Publish) { Write-Host 'Preview only. No lesson or review flags changed.'; return }
  if ((Read-Host 'Type PUBLISH-CALCULUS-20 to publish exactly these pairs') -cne 'PUBLISH-CALCULUS-20') { throw 'Publication cancelled' }
  $result = @()
  foreach ($item in $plan) {
    if ($item.faStatus -eq 'published' -and $item.enStatus -eq 'published') {
      $result += [pscustomobject]@{slug=$item.slug;status='already published'}
      continue
    }
    $reply = Api "/learning/lessons/$($item.faId)/publish-pair" 'POST' @{ confirmSingle = $false }
    $members = @($reply.lessons)
    if ($members.Count -ne 2 -or @($members | Where-Object { $_.status -eq 'published' -and $_.id -in @($item.faId,$item.enId) }).Count -ne 2) { throw "Unexpected publish response: $($item.slug)" }
    $result += [pscustomobject]@{slug=$item.slug;status='published'}
    Write-Host "$($item.slug): published pair"
  }
  $result | Format-Table -AutoSize | Out-Host
  Write-Host 'CMS publication returned success for all 20 pairs. Verify production build and public URLs; this is not browser QA.'
} finally {
  if ($loggedIn) { try { Refresh-Csrf; $null = Api '/auth/logout' 'POST' @{} } catch { Write-Warning 'Logout request did not complete; close the admin session.' } }
}
