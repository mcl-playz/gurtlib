# GurtLib
GurtLib is aimed to be very similar to Flask.

Features:
- Static File Serving
- Templating
- File Rendering
- URL Parameters
- (soon) JSON server responses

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
