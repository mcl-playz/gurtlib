# GurtLib
GurtLib is a lightweight Python library for building simple web applications. It serves as an HTTP server that can handle secure connections using TLS and route incoming requests to specific functions based on the URL path. It's designed to be a straightforward gateway for serving content and handling basic web logic.

**Key Features**
- URL Routing: GurtLib allows developers to define URL routes using a decorator-based syntax (@app.route("/path")). It supports dynamic URL parameters (e.g., <id>) to capture variable parts of a URL and pass them to the corresponding function.
- Templating: GurtLib includes a templating system that allows for HTML file rendering. It can render a view file, inject it into a main layout file, and replace placeholder variables ({{ variable }}) with provided data. This helps separate the presentation layer from the application logic.
- Static File Serving: The framework can automatically serve static files (e.g., CSS, JavaScript) from a designated static directory, handling common assets without needing a dedicated route for each file.

**To Do**
- Add support for different types of requests (PATCH, DELETE, PUT, POST)
- Add support for multiple layout files

## File Structure
The default file structure (currently can't be changed) is:
```
examplegurtserver
├── certs
│   ├── cert.pem
│   └── key.pem
├── src
│   ├── layouts
│   │   └── main.gurt
│   └── views
│       ├── index.gurt
│       ├── nolayout.gurt
│       └── post.gurt
└── main.py
```

## An example server
### main.py
```py
from gurtlib import Gurt

app = Gurt()

# You can render a file using a layout using app.render()
# Currently, only 1 layout is supported (src/layouts/main.gurt)
@app.route("/")
def index():
    return app.render("index.gurt") # src/views/index.gurt

# You can define URL parameters like this
@app.route("/post/<id>")
def post(id):
    return app.render("post.gurt", id=id) # The ID parameter is being parsed into the view

# You can render without a layout using app.render_file() 
@app.route("/nolayout")
def nolayout():
    return app.render_file("nolayout.gurt")

# Start the server
app.init()
```

### main.gurt
```xml
<head>
    <title>GurtLib Example</title>
    <style>
        body {
            font-sans
        }
    </style>
</head>
<body>
    <h1>Example</h1>
    {{{ body }}}
</body>
```

### post.gurt
```xml
<h3>The post ID is {{id}}</h3>
```

### nolayout.gurt
```xml
<p>This page has no layout</p>
```
