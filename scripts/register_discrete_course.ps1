# Locally authenticated registration of the two Discrete Mathematics draft course rows.
# No publish, merge, or lesson mutations. Default is read-only inspection.
[CmdletBinding()]
param([switch]$CreateDrafts)
$ErrorActionPreference = 'Stop'
$base = 'https://tahamohamadi.ir/api/v1/admin'
$origin = 'https://tahamohamadi.ir'
$manifest = @'
{"slug":"discrete-mathematics","locales":["fa","en"],"title":{"fa":"\u0631\u06cc\u0627\u0636\u06cc\u0627\u062a \u06af\u0633\u0633\u062a\u0647","en":"Discrete Mathematics"},"description":{"fa":"\u0622\u0645\u0648\u0632\u0634 \u062f\u0627\u0646\u0634\u06af\u0627\u0647\u06cc \u0645\u0633\u062a\u0642\u0644 \u0631\u06cc\u0627\u0636\u06cc\u0627\u062a \u06af\u0633\u0633\u062a\u0647 \u0627\u0632 \u0645\u0646\u0637\u0642 \u0648 \u0627\u062b\u0628\u0627\u062a \u062a\u0627 \u0633\u0627\u062e\u062a\u0627\u0631\u0647\u0627\u06cc \u06af\u0633\u0633\u062a\u0647\u060c \u062a\u062d\u0644\u06cc\u0644 \u0627\u0644\u06af\u0648\u0631\u06cc\u062a\u0645\u060c \u0627\u062d\u062a\u0645\u0627\u0644 \u0648 \u067e\u0631\u0648\u0698\u0647\u200c\u0647\u0627\u06cc \u0645\u0647\u0646\u062f\u0633\u06cc\u061b \u06f6\u06f7 \u062f\u0631\u0633 \u062f\u0631 \u06f1\u06f0 \u0641\u0635\u0644.","en":"Independent undergraduate discrete mathematics, from logic and proof to discrete structures, algorithm analysis, probability and engineering projects; 67 lessons in 10 chapters."},"level":"beginner","kind":"study","source":{"title":"Mathematics for Computer Science; Discrete Mathematics: An Open Introduction","authors":"Eric Lehman, F. Thomson Leighton, Albert R. Meyer; Oscar Levin","edition":"MIT 6.1200J Spring 2024 readings; DMOI 4th edition"},"files":["chapters/01-logic-and-proofs.lmd","chapters/02-sets-functions-cardinality.lmd","chapters/03-induction-and-recursion.lmd","chapters/04-number-theory.lmd","chapters/05-counting-combinatorics.lmd","chapters/06-relations-and-orders.lmd","chapters/07-graphs-and-trees.lmd","chapters/08-recurrences-and-algorithms.lmd","chapters/09-boolean-and-probability.lmd","chapters/10-cumulative-review.lmd","glossary.lmd"]}
'@ | ConvertFrom-Json
$slug = 'discrete-mathematics'
$session = New-Object Microsoft.PowerShell.Commands.WebRequestSession
$headers = @{ Origin=$origin; Referer="$origin/admin/" }
function Api([string]$Path,[string]$Method='GET',$Body=$null) {
    $requestArgs = @{ Uri="$base$Path"; Method=$Method; WebSession=$session; Headers=$headers; ErrorAction='Stop'; MaximumRedirection=0 }
    if ($null -ne $Body) {
        $requestArgs.ContentType='application/json; charset=utf-8'
        $requestArgs.Body=[System.Text.Encoding]::UTF8.GetBytes(($Body | ConvertTo-Json -Compress -Depth 10))
    }
    Invoke-RestMethod @requestArgs
}
function Refresh-Csrf {
    $token=(Api '/auth/csrf').csrfToken
    if (-not $token) { throw 'No CSRF token returned' }
    $headers['X-CSRFToken']=$token
}
function Get-Course([string]$Locale) {
    $rows=@(); $page=1
    do {
        $response=Api "/content/course?locale=$Locale&q=$slug&page=$page&pageSize=100"
        $rows+=@($response.items | Where-Object { $_.slug -ceq $slug -and $_.locale -ceq $Locale })
        $page++
    } while (($page-1)*100 -lt $response.total)
    if ($rows.Count -gt 1) { throw "Ambiguous $Locale course" }
    if ($rows.Count -eq 1) {
        $detail=Api "/content/course/$($rows[0].id)"
        if ($detail.slug -cne $slug -or $detail.locale -cne $Locale) { throw 'Unexpected course detail' }
        if ($detail.status -notin @('draft','review','published')) { throw "Unexpected lifecycle status for $Locale" }
        return $detail
    }
    return $null
}
function Check-Pair($fa,$en) {
    if ($null -eq $fa -or $null -eq $en) { throw 'Expected both locale rows' }
    if ([string]$fa.fields.translationKey -cne [string]$en.fields.translationKey) { throw 'Translation keys differ; manual review required' }
}
$loggedIn=$false
try {
    Refresh-Csrf
    $cred=Get-Credential -Message 'Authorized CMS staff email and password'
    if (-not $cred) { throw 'Login cancelled' }
    $otp=Read-Host 'Current administrator TOTP' -AsSecureString
    $ptr=[Runtime.InteropServices.Marshal]::SecureStringToBSTR($otp)
    try {
        $login=Api '/auth/login' 'POST' @{
            email=$cred.UserName; password=$cred.GetNetworkCredential().Password
            otpToken=[Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
        }
    } finally {
        [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)
        Remove-Variable cred,otp -ErrorAction SilentlyContinue
    }
    $loggedIn=$true
    if (-not $login.isStaff -or -not $login.otpVerified) { throw 'Verified staff OTP required' }
    Refresh-Csrf
    $fa=Get-Course 'fa'; $en=Get-Course 'en'
    foreach ($loc in @('fa','en')) {
        $record=if ($loc -eq 'fa') { $fa } else { $en }
        if ($null -eq $record) { Write-Host "$loc : missing; draft creation planned" }
        else { Write-Host "$loc : id=$($record.id) status=$($record.status)" }
    }
    if ($null -ne $fa -and $null -ne $en) {
        Check-Pair $fa $en
        Write-Host 'Both rows already exist and pairing keys match. Nothing written.'
        return
    }
    if (-not $CreateDrafts) { Write-Host 'Read-only preview; no changes.'; return }
    if ((Read-Host 'Type CREATE-DISCRETE-DRAFTS to create only missing locale draft rows') -cne 'CREATE-DISCRETE-DRAFTS') { throw 'Cancelled' }
    if ($null -ne $fa) { $key=$fa.fields.translationKey }
    elseif ($null -ne $en) { $key=$en.fields.translationKey }
    else { $key=[guid]::NewGuid().ToString() }
    foreach ($loc in @('fa','en')) {
        if ($null -ne (Get-Course $loc)) { continue }
        $title=$manifest.title.$loc
        $desc=$manifest.description.$loc
        $fields=@{
            courseKind=$manifest.kind; level=$manifest.level; courseLanguage='bilingual'
            courseFormat='self_paced'; description=$desc; sourceTitle=$manifest.source.title
            sourceAuthors=$manifest.source.authors; sourceEdition=$manifest.source.edition
            translationKey=$key; lastUpdated='2026-12-07'
        }
        $created=Api '/content/course' 'POST' @{locale=$loc; slug=$slug; title=$title; status='draft'; fields=$fields}
        if ($created.status -ne 'draft' -or $created.locale -cne $loc -or $created.slug -cne $slug) { throw 'Unexpected creation response; inspect before retry' }
        Write-Host "Created $loc draft ID $($created.id)"
    }
    $fa=Get-Course 'fa'; $en=Get-Course 'en'
    Check-Pair $fa $en
    Write-Host "Verified pair: fa=$($fa.id), en=$($en.id). Rerun PR 40 dry run. No publication performed."
} finally {
    if ($loggedIn) {
        try { Refresh-Csrf; $null=Api '/auth/logout' 'POST' @{} }
        catch { Write-Warning 'Logout did not complete; close the admin session.' }
    }
}
