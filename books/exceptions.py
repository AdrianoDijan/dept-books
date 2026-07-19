class APIError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(self.message)


class NotFoundAPIError(APIError):
    pass


class ForbiddenAPIError(APIError):
    pass


class ConflictAPIError(APIError):
    pass


class BadRequestAPIError(APIError):
    pass


class DuplicateRegistrationAPIError(ConflictAPIError):
    def __init__(self, email: str) -> None:
        super().__init__(f"Registration request for {email} already exists.")


class AuthorNotFoundAPIError(NotFoundAPIError):
    def __init__(self, email: str) -> None:
        super().__init__(f"Author with email {email} not found.")


class InvalidImageTypeAPIError(BadRequestAPIError):
    def __init__(self, filetype: str) -> None:
        super().__init__(f"Unsupported image type: {filetype}")


class MissingCategoriesAPIError(BadRequestAPIError):
    def __init__(self, categories: list[str]) -> None:
        missing_slugs = ", ".join(categories)
        super().__init__(f"The following categories do not exist: {missing_slugs}")


class SubmissionForbiddenAPIError(ForbiddenAPIError):
    def __init__(self) -> None:
        super().__init__("You are not allowed to submit books for this author.")

class UpdateForbiddenAPIError(ForbiddenAPIError):
    def __init__(self) -> None:
        super().__init__("You are not allowed to update this book.")

class BookNotFoundAPIError(NotFoundAPIError):
    def __init__(self, isbn: str) -> None:
        super().__init__(f"Book with ISBN {isbn} not found.")