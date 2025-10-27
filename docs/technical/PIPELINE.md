## How it works
- The ubuntu laptop regularly checks for updates on dev (any new commits)
- If so, it pulls those updates and transfers **only the src directory** to the robot. 
- Finally, it calls the start.sh inside the src dir from the src dir of the robot.

## How to start the pipeline
If you want to manually upload your code (or rerun the start script):
- Go to the root dir of this repo.
- Run the script ```sh ./updates/update.sh```
- *(This does not pull any updates from origin!)*

If you want to download any new commits from GitHub:
- Go to the root dir of this repo.
- Run the script ```sh ./updates/check_update.sh```
- - (If it says there are no updates, try using the updates/update.sh script)
