# Graph Matrices in Software Testing

A comprehensive Django web application for generating and analyzing graph matrices in software testing, based on control flow graphs. This application implements the concepts from GeeksforGeeks articles on graph matrices and cyclomatic complexity calculation.

## Features

### Core Functionality
- **Control Flow Graph Management**: Create, edit, and manage control flow graphs
- **Graph Matrix Generation**: Automatically generate adjacency matrices from control flow graphs
- **Connection Matrix**: Generate binary matrices for reachability analysis
- **Cyclomatic Complexity**: Calculate V(G) = E - N + 2P for software complexity metrics
- **Interactive Web Interface**: Modern Bootstrap-based UI for easy graph manipulation

### Web Interface
- **Dashboard**: Overview of all control flow graphs
- **Graph Detail View**: Display matrices, complexity calculations, and graph statistics
- **Graph Creation**: Form-based interface for creating new graphs
- **Node & Edge Management**: Add, edit, and delete nodes and edges with validation
- **Example Graphs**: Pre-built examples from GeeksforGeeks articles

### API Endpoints
- `/api/matrix-data/<graph_id>/`: JSON endpoint for graph matrix data
- `/api/cyclomatic-complexity/<graph_id>/`: JSON endpoint for complexity calculations

## Technology Stack

- **Backend**: Django 5.0.2
- **Database**: SQLite (default, easily configurable)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Matrix Operations**: NumPy for efficient calculations
- **Admin Interface**: Django Admin with custom configurations

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/gautamk1512/Graph-Matrices-in-Software-Testing.git
   cd Graph-Matrices-in-Software-Testing
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Web Interface: http://127.0.0.1:8000/
   - Admin Interface: http://127.0.0.1:8000/admin/

## Usage

### Creating a Control Flow Graph

1. Navigate to the home page
2. Click "Create New Graph"
3. Enter graph name and description
4. Add nodes with unique integer IDs
5. Add edges between nodes with labels
6. Save and view the generated matrices

### Understanding the Output

#### Graph Matrix
- Shows connections between nodes with edge labels
- Non-zero entries indicate direct connections
- Self-loops are supported

#### Connection Matrix
- Binary matrix (0s and 1s)
- Used for cyclomatic complexity calculation
- Shows reachability between nodes

#### Cyclomatic Complexity
- Formula: V(G) = E - N + 2P
- E = Number of edges
- N = Number of nodes
- P = Number of connected components
- Higher values indicate more complex code paths

### Example Graph

The application includes a pre-built example based on the GeeksforGeeks article:

**Nodes**: 1, 2, 3, 4
**Edges**: 
- 1 → 2 (label: a)
- 2 → 3 (label: b)
- 3 → 4 (label: c)
- 2 → 4 (label: d)

**Resulting Matrices**:
- Graph Matrix: Shows edge labels
- Connection Matrix: Binary representation
- Cyclomatic Complexity: V(G) = 4 - 4 + 2(1) = 2

## Project Structure

```
Graph-Matrices-in-Software-Testing/
├── graph_matrices/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── testing/                 # Main application
│   ├── models.py           # Data models (Graph, Node, Edge)
│   ├── views.py            # Web views and API endpoints
│   ├── forms.py            # Django forms and formsets
│   ├── admin.py            # Admin interface configuration
│   ├── urls.py             # URL routing
│   └── templates/          # HTML templates
│       └── testing/
│           ├── base.html
│           ├── index.html
│           ├── graph_detail.html
│           ├── create_graph.html
│           ├── edit_graph.html
│           └── manage_nodes_edges.html
├── requirements.txt         # Python dependencies
├── manage.py               # Django management script
└── README.md               # This file
```

## Models

### ControlFlowGraph
- `name`: Graph identifier
- `description`: Optional description
- `created_at`, `updated_at`: Timestamps

### Node
- `graph`: Foreign key to ControlFlowGraph
- `node_id`: Unique integer identifier within graph
- `label`: Optional display label

### Edge
- `graph`: Foreign key to ControlFlowGraph
- `from_node`, `to_node`: Node references
- `label`: Edge identifier (typically single letter)

## API Documentation

### GET /api/matrix-data/{graph_id}/
Returns JSON with graph matrix data:
```json
{
  "matrix": [["a", ""], ["", "b"]],
  "nodes": [{"id": 1, "label": "Start"}, {"id": 2, "label": "End"}],
  "edges": [{"from": 1, "to": 2, "label": "a"}]
}
```

### GET /api/cyclomatic-complexity/{graph_id}/
Returns JSON with complexity calculation:
```json
{
  "cyclomatic_complexity": 2,
  "edges": 3,
  "nodes": 4,
  "components": 1
}
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Testing

Run the Django test suite:
```bash
python manage.py test
```

## Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure a production database (PostgreSQL recommended)
3. Set up static file serving
4. Use a WSGI server like Gunicorn
5. Configure environment variables for sensitive settings

## License

This project is open source and available under the [MIT License](LICENSE).

## References

- [GeeksforGeeks: Graph Matrices in Software Testing](https://www.geeksforgeeks.org/)
- [Cyclomatic Complexity in Software Testing](https://www.geeksforgeeks.org/)
- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)

## Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/gautamk1512/Graph-Matrices-in-Software-Testing/issues) page
2. Create a new issue with detailed description
3. Include steps to reproduce any bugs

## Acknowledgments

- GeeksforGeeks for the theoretical foundation
- Django community for the excellent framework
- Bootstrap team for the UI components
- NumPy developers for matrix operations

---

**Author**: Gautam Kumar  
**Repository**: https://github.com/gautamk1512/Graph-Matrices-in-Software-Testing  
**Version**: 1.0.0  
**Last Updated**: September 2025