import uvicorn
from pdfparser.app import app

def main():
    """
    Main entry point to run the application.
    """
    uvicorn.run("pdfparser.app:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    main()
