# Round Robin Flask App

This project is a simple web application built using Flask that implements a round-robin ticket serving system. It allows users to add customers to a queue, serve them in a round-robin manner, and view the serving logs.

## Project Structure

```
round-robin-flask-app
├── app.py                # Main application file
├── templates
│   ├── home.html        # HTML template for the home page
│   └── serve.html       # HTML template for displaying serving output
├── static
│   └── style.css        # CSS styles for the application
└── README.md            # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd round-robin-flask-app
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install the required packages:**
   ```bash
   pip install Flask
   ```

## Usage

1. **Run the application:**
   ```bash
   python app.py
   ```

2. **Open your web browser and go to:**
   ```
   http://127.0.0.1:5000/
   ```

3. **Add customers to the queue using the form on the home page.**

4. **Click on "Start Serving" to serve customers in a round-robin manner.**

5. **View the serving logs on the serving output page.**

6. **Use the reset button to clear the queue and logs.**

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.