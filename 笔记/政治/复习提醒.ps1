# 政治复习提醒
# 扫描 笔记\政治 下所有 *-背诵填空.md，读取 frontmatter 的 next_review
# 到期：弹 Windows 通知 + 打开复习看板

$root = '<VAULT>\笔记\政治'
$today = Get-Date -Format 'yyyy-MM-dd'
$board = 'obsidian://open?vault=Obsidian%20Vault&file=%E7%AC%94%E8%AE%B0%2F%E6%94%BF%E6%B2%BB%2F%E6%AF%9B%E4%B8%AD%E7%89%B9%2F00-%E5%A4%8D%E4%B9%A0%E7%9C%8B%E6%9D%BF'

$due = @()
Get-ChildItem -LiteralPath $root -Recurse -Filter '*-背诵填空.md' -ErrorAction SilentlyContinue | ForEach-Object {
    $head = Get-Content -LiteralPath $_.FullName -TotalCount 25 -Encoding UTF8 -ErrorAction SilentlyContinue
    foreach ($line in $head) {
        if ($line -match '^next_review:\s*(\d{4}-\d{2}-\d{2})') {
            if ($Matches[1] -le $today) {
                $due += [pscustomobject]@{
                    Name = ($_.BaseName -replace '-背诵填空$', '')
                    Date = $Matches[1]
                }
            }
            break
        }
    }
}

if ($due.Count -eq 0) {
    $title = '政治复习：今天无到期'
    $body = '按计划休息，或提前背下一篇。'
} else {
    $title = "政治复习：$($due.Count) 篇到期"
    $body = ($due | ForEach-Object { "$($_.Name) $($_.Date)" }) -join '；'
}

# Windows 通知
try {
    [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
    [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null
    $escaped = [System.Security.SecurityElement]::Escape($body)
    $boardXml = $board -replace '&', '&amp;'
    $xmlString = @"
<toast activationType="protocol" launch="$boardXml">
  <visual>
    <binding template="ToastGeneric">
      <text>$title</text>
      <text>$escaped</text>
    </binding>
  </visual>
</toast>
"@
    $xml = New-Object Windows.Data.Xml.Dom.XmlDocument
    $xml.LoadXml($xmlString)
    $toast = New-Object Windows.UI.Notifications.ToastNotification $xml
    $appId = '{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\WindowsPowerShell\v1.0\powershell.exe'
    [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($appId).Show($toast)
} catch {
    # 通知失败则直接打开看板
}

if ($due.Count -gt 0) {
    Start-Process $board
}
