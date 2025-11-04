# Setting Up GitHub Repository

Follow these steps to create and push this project to GitHub.

## Step 1: Create Repository on GitHub

1. Go to https://github.com/new
2. Repository name: `drowsiness-detection` (or your preferred name)
3. Description: "Real-time drowsiness and fatigue detection system using computer vision"
4. Choose **Public** or **Private**
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

## Step 2: Initialize Git and Push (Using Git Commands)

Open PowerShell or Git Bash in your project directory:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Drowsiness Detection System"

# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/IshaanGhost/drowsiness-detection.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Alternative - Using GitHub CLI (If Installed)

```bash
# Create and push in one command
gh repo create drowsiness-detection --public --source=. --remote=origin --push
```

## Step 4: Verify

Visit your repository: https://github.com/IshaanGhost/drowsiness-detection

You should see all files uploaded!

## Notes

- The `.gitignore` file excludes:
  - Large model files (shape_predictor_68_face_landmarks.dat)
  - Python cache files
  - Virtual environments
  - IDE files

- Users will need to download the model file separately (instructions in README)

## Adding Large Files Later (If Needed)

If you want to include the model file, use Git LFS:

```bash
# Install Git LFS
git lfs install

# Track the large file
git lfs track "*.dat"

# Add and commit
git add .gitattributes
git add shape_predictor_68_face_landmarks.dat
git commit -m "Add model file with Git LFS"
git push
```

