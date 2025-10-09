from fastapi import APIRouter, Form
# Direct inline route without routers file.
router = APIRouter(prefix="/contact-us", tags=["Contact"])
from pydantic import BaseModel

@router.post("/contactus-with-form")
async def contact_form(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...)
):
    # Here, no database involved
    # You can send email directly using these variables
    print(f"Name: {name}, Email: {email}, Message: {message}")
    return {"status": "Message sent successfully"}

class ContactForm(BaseModel):
    name: str
    email: str
    message: str

@router.post("/contactus-with-json")
async def contact_form(form: ContactForm):
    # form is a Pydantic model
    print(form.name, form.email, form.message)
    # Send email or any action
    return {"status": "Message sent successfully"}