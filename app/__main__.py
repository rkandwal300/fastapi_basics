"""This is the entry point of the application"""
import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", reload=True, port=8080)
