from fastapi import FastAPI
from .routes import book_routes,contact_routes,author_routes,category_routes,library_register_routes, user_routes

app = FastAPI(title="Bookstore API")

# Register routers
app.include_router(book_routes.router)
app.include_router(contact_routes.router)
app.include_router(author_routes.router)
app.include_router(library_register_routes.router)
app.include_router(category_routes.router)
app.include_router(user_routes.router)