# Reusable follow-up prompt

Use this prompt when continuing the VALP Systems work after the current iteration:

You are continuing an EC2-first deployment starter for VALP Systems. Keep the solution simple, manual, and deployable now, while preserving a path to future growth into a more distributed or containerized architecture.

Goals:
- Keep the backend runnable without Docker for local validation and EC2-style deployment.
- Preserve a clean API surface under /api for future service split or microservice evolution.
- Keep the frontend lightweight and easy to host from the same server.
- Prefer simple, documented deployment steps over heavy infrastructure complexity.
- Remove unnecessary files or folders when they are clearly dead weight.

Constraints:
- Do not introduce unnecessary complexity.
- Prefer small, verified changes.
- Keep deployment instructions clear for manual EC2 setup.
- Maintain compatibility with the current FastAPI backend and simple frontend flow.

When you make changes:
1. Remove clearly unnecessary files or folders.
2. Keep the app runnable locally before changing deployment behavior.
3. Verify the backend with pytest and confirm the main app routes work.
4. Update docs or deployment notes if the workflow changes.
5. Summarize the exact files changed and how to run the app.
