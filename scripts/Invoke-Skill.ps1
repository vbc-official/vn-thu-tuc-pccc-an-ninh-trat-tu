<#
.SYNOPSIS
PowerShell runner for standalone skill repository vn-thu-tuc-pccc-an-ninh-trat-tu.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/vn-thu-tuc-pccc-an-ninh-trat-tu'
)

$ErrorActionPreference = 'Stop'
$SkillId = '511'
$SkillSlug = 'vn-thu-tuc-pccc-an-ninh-trat-tu'
$RepoUrl = 'https://github.com/vbc-official/vn-thu-tuc-pccc-an-ninh-trat-tu.git'

$RequiredInputs = @(
    @{ Field = 'Loại hình cơ sở'; Detail = 'Nhà xưởng, kho hàng, văn phòng, cơ sở lưu trú hoặc ngành nghề ANTT.' },
    @{ Field = 'Quy mô diện tích & Khối tích'; Detail = 'Diện tích sàn (m2), số tầng và khối tích công trình (m3).' }
)
$Checklist = @(
    'Bộ hồ sơ PCCC cơ sở hoặc hồ sơ xin cấp GCN đủ điều kiện ANTT',
    'Bảng kiểm an toàn lối thoát nạn và thiết bị PCCC định kỳ'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập Hồ sơ Thủ tục Hành chính Thẩm duyệt Nghiệm thu PCCC và Đủ điều kiện An ninh Trật tự'
            Category = 'Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
