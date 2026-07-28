$projectRoot = Split-Path -Parent $PSScriptRoot
$releaseRoot = Join-Path $projectRoot "release"
$stageRoot = Join-Path $projectRoot "package-v2"

Remove-Item -LiteralPath $stageRoot -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path $releaseRoot, $stageRoot | Out-Null

$fullStage = Join-Path $stageRoot "aws-aif-quiz-v2"
$runStage = Join-Path $stageRoot "execucao-v2"
New-Item -ItemType Directory -Force -Path $fullStage, $runStage | Out-Null

$filesToCopy = @(
    "main.py",
    "questions.json",
    "fixation_questions.json",
    "service_memory_cards.json",
    "service_list.json",
    "service_reference.md",
    "requirements.txt",
    "build.bat",
    "aws_aif_quiz.spec",
    "README.md"
)

foreach ($file in $filesToCopy) {
    Copy-Item -LiteralPath (Join-Path $projectRoot $file) -Destination $fullStage
}

Copy-Item -LiteralPath (Join-Path $projectRoot "assets") -Destination $fullStage -Recurse
Copy-Item -LiteralPath (Join-Path $projectRoot "scripts") -Destination $fullStage -Recurse
Copy-Item -LiteralPath (Join-Path $projectRoot "src") -Destination $fullStage -Recurse

New-Item -ItemType Directory -Force -Path (Join-Path $fullStage "dist") | Out-Null
$exePath = Join-Path $projectRoot "dist\\AWS-AIF-Quiz-V2.exe"
Copy-Item -LiteralPath $exePath -Destination (Join-Path $fullStage "dist")
Copy-Item -LiteralPath $exePath -Destination $runStage

$fullZip = Join-Path $releaseRoot "AWS-AIF-Quiz-V2-projeto-completo.zip"
$runZip = Join-Path $releaseRoot "AWS-AIF-Quiz-V2-execucao.zip"

Remove-Item -LiteralPath $fullZip, $runZip -Force -ErrorAction SilentlyContinue
Compress-Archive -LiteralPath $fullStage -DestinationPath $fullZip -CompressionLevel Optimal
Compress-Archive -LiteralPath (Join-Path $runStage "AWS-AIF-Quiz-V2.exe") -DestinationPath $runZip -CompressionLevel Optimal

Get-Item $exePath, $fullZip, $runZip | Select-Object FullName, Length, LastWriteTime
