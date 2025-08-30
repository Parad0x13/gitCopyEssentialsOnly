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

# [TODO] Make it so non fully commited repositories are detected and script abandons before continuing and warning the user

import sys
import os
import subprocess
import shutil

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

# Warn the user of things they should look out for running this command
print("Folder exists and is in fact a git repository")
print("[NOTE] Ensure everything is committed BEFORE running this command")
print("    Otherwise you maybe copying an EMPTY or INCOMPLETE repository!!!\n")

# Create a formatted location to pass to git
os.chdir(fullRepoLocation)
#parentDir = os.path.dirname(os.getcwd())
workingDir = os.getcwd().split("\\")[-1]
formatted_newRepoLocation = "..\\" + workingDir + ".git"
print(formatted_newRepoLocation)

# Now all we need to do is copy the .git folder to the parent directory, properly formatted of course
try:
    print("Processing... If this seems to be taking a long time it may be because you are writing to an external drive.\n.git folders traditionally have lots of files. This should finish eventually")
    shutil.copytree(fullRepoLocation + "\\.git", formatted_newRepoLocation)    # [NOTE] For some reason this seems to remove the hidden folder flag... Not sure why tbh
    print("Success! To turn this back into a proper repository again just run:\n    git clone project.git project")
except:
    print("Unable to copy git repository for some reason... Maybe it already exists?")
