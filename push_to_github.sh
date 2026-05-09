#!/bin/bash

# FMCG Medallion Architecture - Git Push Script
# This script completes the git initialization and pushes to GitHub

echo "============================================================"
echo "FMCG Medallion Architecture - GitHub Push Script"
echo "============================================================"
echo ""

# Navigate to repository
cd /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture
echo "Working directory: $(pwd)"
echo ""

# Fix git ownership
echo "Step 1: Fixing git ownership..."
git config --global --add safe.directory /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture
echo "✓ Safe directory added"
echo ""

# Configure git user
echo "Step 2: Configuring git user..."
cd /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture/.git/../
git config user.name "Sarthak Sharma"
git config user.email "sarthak5634sharma@gmail.com"
echo "✓ Git user configured"
echo ""

# Add files
echo "Step 3: Adding files..."
git add .
echo "✓ Files added"
echo ""

# Commit
echo "Step 4: Creating commit..."
git commit -m "Initial commit: FMCG Medallion Architecture with complete DDL schema"
echo "✓ Commit created"
echo ""

# Rename branch
echo "Step 5: Renaming branch to main..."
git branch -M main
echo "✓ Branch renamed"
echo ""

# Add remote
echo "Step 6: Adding remote..."
git remote add origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git 2>/dev/null || \
    git remote set-url origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git
echo "✓ Remote configured"
echo ""

# Show status
echo "Step 7: Repository status"
git status
echo ""

echo "============================================================"
echo "READY TO PUSH!"
echo "============================================================"
echo ""
echo "To push to GitHub, run:"
echo "  git push -u origin main"
echo ""
echo "You'll be prompted for:"
echo "  Username: Sarthakkk16"
echo "  Password: Your GitHub Personal Access Token"
echo ""
echo "Get token at: https://github.com/settings/tokens"
echo "============================================================"
