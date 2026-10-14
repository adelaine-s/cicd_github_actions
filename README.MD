Issues encountered + learn new:

- remember when you clone a remote repo, it will include the very root folder (e.g. github_actions_assignment)

- there was a lingering problem at the `build.yaml` file. (2 problems)
  - import path was wrong. solved by adding `__init__.py` to tests folder, this will make folder as a module where you can `import main from app`
  - ensure that `response.data` in test file is exactly the same as the flask response

- you must add docker login
