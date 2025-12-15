from fastapi import FastAPI
from Handler.user_routes import router as UserRouter
from Handler.author_routes import router as AuthorRouter
from Handler.book_routes import router as BookRouter

app = FastAPI()

app.include_router(UserRouter, prefix="/user", tags=["User"])
app.include_router(AuthorRouter, prefix="/author", tags=["Author"])
app.include_router(BookRouter, prefix="/book", tags=["Book"])
