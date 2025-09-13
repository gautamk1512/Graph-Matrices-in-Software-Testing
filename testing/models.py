from django.db import models
import numpy as np
import json


class ControlFlowGraph(models.Model):
    """
    Model to represent a Control Flow Graph for software testing.
    """
    name = models.CharField(max_length=100, help_text="Name of the control flow graph")
    description = models.TextField(blank=True, help_text="Description of the graph")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    def get_nodes_count(self):
        """Return the number of nodes in this graph."""
        return self.nodes.count()
    
    def get_edges_count(self):
        """Return the number of edges in this graph."""
        return self.edges.count()
    
    def generate_graph_matrix(self):
        """
        Generate the graph matrix representation of the control flow graph.
        Returns a dictionary with matrix data and node/edge mappings.
        """
        nodes = list(self.nodes.all().order_by('node_id'))
        edges = list(self.edges.all())
        
        if not nodes:
            return {'matrix': [], 'nodes': [], 'edges': []}
        
        # Create matrix of size n x n where n is number of nodes
        n = len(nodes)
        matrix = [[''] * n for _ in range(n)]
        
        # Create node mapping (node_id -> matrix index)
        node_mapping = {node.node_id: i for i, node in enumerate(nodes)}
        
        # Fill matrix with edge labels
        for edge in edges:
            from_idx = node_mapping.get(edge.from_node.node_id)
            to_idx = node_mapping.get(edge.to_node.node_id)
            
            if from_idx is not None and to_idx is not None:
                if matrix[from_idx][to_idx]:
                    matrix[from_idx][to_idx] += f", {edge.label}"
                else:
                    matrix[from_idx][to_idx] = edge.label
        
        return {
            'matrix': matrix,
            'nodes': [{'id': node.node_id, 'label': node.label} for node in nodes],
            'edges': [{'from': edge.from_node.node_id, 'to': edge.to_node.node_id, 'label': edge.label} for edge in edges]
        }
    
    def generate_connection_matrix(self):
        """
        Generate the connection matrix (binary matrix) for cyclomatic complexity calculation.
        """
        nodes = list(self.nodes.all().order_by('node_id'))
        edges = list(self.edges.all())
        
        if not nodes:
            return {'matrix': [], 'nodes': []}
        
        n = len(nodes)
        matrix = [[0] * n for _ in range(n)]
        
        # Create node mapping
        node_mapping = {node.node_id: i for i, node in enumerate(nodes)}
        
        # Fill matrix with 1s where edges exist
        for edge in edges:
            from_idx = node_mapping.get(edge.from_node.node_id)
            to_idx = node_mapping.get(edge.to_node.node_id)
            
            if from_idx is not None and to_idx is not None:
                matrix[from_idx][to_idx] = 1
        
        return {
            'matrix': matrix,
            'nodes': [{'id': node.node_id, 'label': node.label} for node in nodes]
        }
    
    def calculate_cyclomatic_complexity(self):
        """
        Calculate cyclomatic complexity using the connection matrix method.
        """
        connection_data = self.generate_connection_matrix()
        matrix = connection_data['matrix']
        
        if not matrix:
            return 0
        
        # Step 1: Count 1s in each row
        row_counts = []
        for row in matrix:
            count = sum(row)
            if count > 0:
                row_counts.append(count - 1)  # Step 2: Subtract 1 from non-zero counts
        
        # Step 3: Add all counts
        total = sum(row_counts)
        
        # Step 4: Add 1 to get cyclomatic complexity
        cyclomatic_complexity = total + 1
        
        return cyclomatic_complexity


class Node(models.Model):
    """
    Model to represent a node in the control flow graph.
    """
    graph = models.ForeignKey(ControlFlowGraph, on_delete=models.CASCADE, related_name='nodes')
    node_id = models.IntegerField(help_text="Unique identifier for the node within the graph")
    label = models.CharField(max_length=50, blank=True, help_text="Optional label for the node")
    
    class Meta:
        unique_together = ('graph', 'node_id')
        ordering = ['node_id']
    
    def __str__(self):
        return f"Node {self.node_id} ({self.graph.name})"


class Edge(models.Model):
    """
    Model to represent an edge in the control flow graph.
    """
    graph = models.ForeignKey(ControlFlowGraph, on_delete=models.CASCADE, related_name='edges')
    from_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name='outgoing_edges')
    to_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name='incoming_edges')
    label = models.CharField(max_length=10, help_text="Edge label (e.g., 'a', 'b', 'c')")
    
    class Meta:
        unique_together = ('graph', 'from_node', 'to_node', 'label')
    
    def __str__(self):
        return f"Edge {self.label}: {self.from_node.node_id} -> {self.to_node.node_id}"
