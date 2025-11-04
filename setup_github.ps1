# GitHub Repository Setup Script
# This script helps you push this project to GitHub

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "GitHub Repository Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
$gitInstalled = Get-Command git -ErrorAction SilentlyContinue
if (-not $gitInstalled) {
    Write-Host "[ERROR] Git is not installed!" -ForegroundColor Red
    Write-Host "Please install Git from: https://git-scm.com/download/win" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Press any key to open Git download page..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    Start-Process "https://git-scm.com/download/win"
    exit 1
}

Write-Host "[OK] Git is installed" -ForegroundColor Green
Write-Host ""

# Get repository name
$repoName = Read-Host "Enter GitHub repository name (default: drowsiness-detection)"
if ([string]::IsNullOrWhiteSpace($repoName)) {
    $repoName = "drowsiness-detection"
}

# Get GitHub username
$githubUser = Read-Host "Enter your GitHub username (default: IshaanGhost)"
if ([string]::IsNullOrWhiteSpace($githubUser)) {
    $githubUser = "IshaanGhost"
}

Write-Host ""
Write-Host "Repository will be: https://github.com/$githubUser/$repoName" -ForegroundColor Cyan
Write-Host ""

# Check if already a git repository
if (Test-Path ".git") {
    Write-Host "[INFO] Git repository already initialized" -ForegroundColor Yellow
    $continue = Read-Host "Continue with setup? (y/n)"
    if ($continue -ne "y" -and $continue -ne "Y") {
        exit 0
    }
} else {
    Write-Host "Initializing git repository..." -ForegroundColor Yellow
    git init
}

Write-Host ""
Write-Host "Adding files to git..." -ForegroundColor Yellow
git add .

Write-Host ""
Write-Host "Creating initial commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Drowsiness Detection System"

Write-Host ""
Write-Host "Setting up remote..." -ForegroundColor Yellow
# Check if remote already exists
$remoteExists = git remote get-url origin -ErrorAction SilentlyContinue
if ($remoteExists) {
    Write-Host "[INFO] Remote 'origin' already exists: $remoteExists" -ForegroundColor Yellow
    $updateRemote = Read-Host "Update remote URL? (y/n)"
    if ($updateRemote -eq "y" -or $updateRemote -eq "Y") {
        git remote set-url origin "https://github.com/$githubUser/$repoName.git"
    }
} else {
    git remote add origin "https://github.com/$githubUser/$repoName.git"
}

Write-Host ""
Write-Host "Setting branch to 'main'..." -ForegroundColor Yellow
git branch -M main

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "IMPORTANT: Create the repository on GitHub first!" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Go to: https://github.com/new" -ForegroundColor White
Write-Host "2. Repository name: $repoName" -ForegroundColor White
Write-Host "3. DO NOT initialize with README, .gitignore, or license" -ForegroundColor White
Write-Host "4. Click 'Create repository'" -ForegroundColor White
Write-Host ""
Write-Host "Press any key after creating the repository to push..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Write-Host ""
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
Write-Host ""

try {
    git push -u origin main
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "[SUCCESS] Repository pushed to GitHub!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Visit: https://github.com/$githubUser/$repoName" -ForegroundColor Cyan
} catch {
    Write-Host ""
    Write-Host "[ERROR] Push failed. Common issues:" -ForegroundColor Red
    Write-Host "1. Repository not created on GitHub yet" -ForegroundColor Yellow
    Write-Host "2. Authentication required (use GitHub CLI or Personal Access Token)" -ForegroundColor Yellow
    Write-Host "3. Check your internet connection" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "You can push manually later with:" -ForegroundColor Cyan
    Write-Host "  git push -u origin main" -ForegroundColor White
}

Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

