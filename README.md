# Books

## Design decisions
I've decided to use django-ninja for the API layer, mostly because I'm familiar with similar python API frameworks that utilize the similar typehint based approach and I prefer them over some of the more abstracted approaches that wagtail API v2 module provides.

The auth is handled by JWT through django-ninja-jwt.

The workflow is split into multiple parts:
1. The user submits the sign-up request (unique per email)
2. The requests appears in the wagtail admin panel for the admins to authorize. Once the request is authorized, the User and Author objects are created and linked automatically with the random password.
Password reset/email functionality wasn't implemented, so the password needs to be set manually through the admin UI.
3. Once the author user has the credentials, they can authorize using the /api/token endpoints and use the JWT to access other endpoints.
4. The book is submitted through the POST /api/authors/{author_email}/books. The ISBN is the unique identifier that's later used to identify the book from the user side.
5. Submissions can be viewed by any users, but updated just by the user that created them originally, or through the admin UI.

## App structure

API handlers and request/response schemas are inside the books/api folder in their respective subfolders.
Most of the application logic is handled thorugh the app models in books/authors/

If app is being ran locally, the migrations need to be applied manually by running `python3 manage.py migrate` inside the virtual environment.
If provided docker compose is used, the app will run with a postgres DB and will execute the migrations automatically.
