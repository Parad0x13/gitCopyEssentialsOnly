"""
-- PURPOSE --
This script takes a git repository, makes it bare, then copies bare repository to parent directory

The reason someone would want to do this is to keep a local backup up a repository but not duplicate the
files that exist in the working directory which are also duplicated in the .git folders as well
The user may then want to compress this newly created bare repo for documentational purposes

Note that this does NOT ensure that all changes in the current branch, or any other branch for that matter
are currently committed. This labor is left to the user as each repo is unique and will need to be attended to properly

-- USE --
The command line execution for this script may look like this:
python run.py AbsoluteGitRepoLocation
e.g.: python run.py c:/mygitfolder super duper cool
This will be interpreted as several argv commands, however everything outside argv[0] will be concatenated
[NOTE] The git repository MUST be an absolute, as in NOT relative, location
    This is intended for clarity and to make this script easier to write
"""

import sys
import os
import subprocess

# Grab the attempted absolute path to the repo to process
print(sys.argv)
fullRepoLocation = " ".join(sys.argv[1:])
print(fullRepoLocation)

# Make sure this path actually exists
if not os.path.isdir(fullRepoLocation):
    print("The provided absolute path to the git repo does not exist. Please try again")
    exit()

# Make sure it is actually a git repository
if not os.path.isdir(fullRepoLocation + "\\.git"):
    print("This is not a git repository")
    exit()

print("Folder exists and is in fact a git repository")

# Create a formatted location to pass to git
os.chdir(fullRepoLocation)
#parentDir = os.path.dirname(os.getcwd())
workingDir = os.getcwd().split("\\")[-1]
formatted_newRepoLocation = "..\\" + workingDir + "_bare.git"

try:
    subprocess.run(["git", "init", "--bare", formatted_newRepoLocation])
except:
    print("Unable to process git init --bare on this git folder for some reason")
