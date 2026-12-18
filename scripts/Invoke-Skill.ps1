<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-gtd-weekly-review-system.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-gtd-weekly-review-system'
)

$ErrorActionPreference = 'Stop'
$SkillId = '482'
$SkillSlug = 'pro-gtd-weekly-review-system'
$RepoUrl = 'https://github.com/vbc-official/pro-gtd-weekly-review-system.git'

$RequiredInputs = @(
    @{ Field = 'Preferred Tooling'; Detail = 'Task manager, notes app, and calendar currently in use (or willingness to use simple tools).' },
    @{ Field = 'Active Inboxes'; Detail = 'All places where commitments arrive (email, Slack/Teams, physical mail, notes, voice memos).' },
    @{ Field = 'Current Backlog Size'; Detail = 'Approximate number of unorganized tasks, projects, and open loops.' },
    @{ Field = 'Work & Life Contexts'; Detail = 'Typical environments/modes (e.g., @DeepFocus, @Calls, @Errands, @WaitingFor, @Home).' }
)
$Checklist = @(
    'Configured GTD list architecture tailored to the user''s chosen tool.',
    'Guided Mind Sweep prompt list to clear mental backlog.',
    'Printable/bookmarkable 45-minute Weekly Review checklist.',
    'Daily 5-minute morning triage routine.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Implementing Getting Things Done (GTD) Capture and Weekly Reviews'
            Category = 'Career, Productivity & Creator'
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
