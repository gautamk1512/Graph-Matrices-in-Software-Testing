from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import ControlFlowGraph, Node, Edge
from .forms import ControlFlowGraphForm, NodeFormSet, EdgeFormSet, CustomUserCreationForm, CustomAuthenticationForm
import json


def index(request):
    """
    Home page displaying all control flow graphs.
    """
    graphs = ControlFlowGraph.objects.all().order_by('-created_at')
    return render(request, 'testing/index.html', {'graphs': graphs})


def graph_detail(request, graph_id):
    """
    Display detailed view of a control flow graph with matrices and calculations.
    """
    graph = get_object_or_404(ControlFlowGraph, id=graph_id)
    
    # Generate graph matrix
    graph_matrix_data = graph.generate_graph_matrix()
    
    # Generate connection matrix
    connection_matrix_data = graph.generate_connection_matrix()
    
    # Calculate cyclomatic complexity
    cyclomatic_complexity = graph.calculate_cyclomatic_complexity()
    
    # Create node ID lists for easier template access
    graph_node_ids = [node['id'] for node in graph_matrix_data.get('nodes', [])]
    connection_node_ids = [node['id'] for node in connection_matrix_data.get('nodes', [])]
    
    context = {
        'graph': graph,
        'graph_matrix': graph_matrix_data,
        'connection_matrix': connection_matrix_data,
        'cyclomatic_complexity': cyclomatic_complexity,
        'graph_node_ids': graph_node_ids,
        'connection_node_ids': connection_node_ids,
    }
    
    return render(request, 'testing/graph_detail.html', context)


@login_required
def create_graph(request):
    """
    Create a new control flow graph with nodes and edges.
    """
    if request.method == 'POST':
        form = ControlFlowGraphForm(request.POST)
        if form.is_valid():
            graph = form.save()
            messages.success(request, f'Control Flow Graph "{graph.name}" created successfully!')
            return redirect('graph_detail', graph_id=graph.id)
    else:
        form = ControlFlowGraphForm()
    
    return render(request, 'testing/create_graph.html', {'form': form})


@login_required
def edit_graph(request, graph_id):
    """
    Edit an existing control flow graph.
    """
    graph = get_object_or_404(ControlFlowGraph, id=graph_id)
    
    if request.method == 'POST':
        form = ControlFlowGraphForm(request.POST, instance=graph)
        if form.is_valid():
            graph = form.save()
            messages.success(request, f'Control Flow Graph "{graph.name}" updated successfully!')
            return redirect('graph_detail', graph_id=graph.id)
    else:
        form = ControlFlowGraphForm(instance=graph)
    
    return render(request, 'testing/edit_graph.html', {'form': form, 'graph': graph})


@login_required
def manage_nodes_edges(request, graph_id):
    """
    Manage nodes and edges for a specific graph.
    """
    graph = get_object_or_404(ControlFlowGraph, id=graph_id)
    
    if request.method == 'POST':
        node_formset = NodeFormSet(request.POST, instance=graph)
        edge_formset = EdgeFormSet(request.POST, instance=graph)
        
        if node_formset.is_valid() and edge_formset.is_valid():
            node_formset.save()
            edge_formset.save()
            messages.success(request, 'Nodes and edges updated successfully!')
            return redirect('graph_detail', graph_id=graph.id)
    else:
        node_formset = NodeFormSet(instance=graph)
        edge_formset = EdgeFormSet(instance=graph)
    
    context = {
        'graph': graph,
        'node_formset': node_formset,
        'edge_formset': edge_formset,
    }
    
    return render(request, 'testing/manage_nodes_edges.html', context)


@login_required
def create_example_graph(request):
    """
    Create the example graph from GeeksforGeeks article for demonstration.
    """
    # Create the example graph from the article
    graph = ControlFlowGraph.objects.create(
        name="GeeksforGeeks Example",
        description="Example control flow graph from GeeksforGeeks article on Graph Matrices in Software Testing"
    )
    
    # Create nodes (1, 2, 3, 4)
    node1 = Node.objects.create(graph=graph, node_id=1, label="Node 1")
    node2 = Node.objects.create(graph=graph, node_id=2, label="Node 2")
    node3 = Node.objects.create(graph=graph, node_id=3, label="Node 3")
    node4 = Node.objects.create(graph=graph, node_id=4, label="Node 4")
    
    # Create edges (a, b, c, d, e)
    Edge.objects.create(graph=graph, from_node=node1, to_node=node1, label="a")  # Self loop
    Edge.objects.create(graph=graph, from_node=node1, to_node=node2, label="b")
    Edge.objects.create(graph=graph, from_node=node1, to_node=node3, label="c")
    Edge.objects.create(graph=graph, from_node=node2, to_node=node4, label="d")
    Edge.objects.create(graph=graph, from_node=node3, to_node=node4, label="e")
    
    messages.success(request, 'Example graph from GeeksforGeeks article created successfully!')
    return redirect('graph_detail', graph_id=graph.id)


def api_graph_matrix(request, graph_id):
    """
    API endpoint to get graph matrix data as JSON.
    """
    graph = get_object_or_404(ControlFlowGraph, id=graph_id)
    data = graph.generate_graph_matrix()
    return JsonResponse(data)


def api_connection_matrix(request, graph_id):
    """
    API endpoint to get connection matrix data as JSON.
    """
    graph = get_object_or_404(ControlFlowGraph, id=graph_id)
    data = graph.generate_connection_matrix()
    return JsonResponse(data)


def api_cyclomatic_complexity(request, graph_id):
    """
    API endpoint to get cyclomatic complexity as JSON.
    """
    graph = get_object_or_404(ControlFlowGraph, id=graph_id)
    complexity = graph.calculate_cyclomatic_complexity()
    return JsonResponse({'cyclomatic_complexity': complexity})


def signup_view(request):
    """
    Handle user registration/sign-up.
    """
    if request.user.is_authenticated:
        return redirect('testing:index')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now sign in.')
            return redirect('testing:signin')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'testing/signup.html', {'form': form})


def signin_view(request):
    """
    Handle user authentication/sign-in.
    """
    if request.user.is_authenticated:
        return redirect('testing:index')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                return redirect('testing:index')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'testing/signin.html', {'form': form})


def signout_view(request):
    """
    Handle user logout/sign-out.
    """
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        messages.success(request, f'Goodbye, {username}! You have been signed out.')
    return redirect('testing:index')
