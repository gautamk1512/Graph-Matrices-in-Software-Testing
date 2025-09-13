from django import forms
from django.forms import inlineformset_factory
from .models import ControlFlowGraph, Node, Edge


class ControlFlowGraphForm(forms.ModelForm):
    """
    Form for creating and editing Control Flow Graphs.
    """
    class Meta:
        model = ControlFlowGraph
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter graph name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter graph description (optional)'
            })
        }


class NodeForm(forms.ModelForm):
    """
    Form for creating and editing nodes.
    """
    class Meta:
        model = Node
        fields = ['node_id', 'label']
        widgets = {
            'node_id': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
            'label': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Node label (optional)'
            })
        }


class EdgeForm(forms.ModelForm):
    """
    Form for creating and editing edges.
    """
    class Meta:
        model = Edge
        fields = ['from_node', 'to_node', 'label']
        widgets = {
            'from_node': forms.Select(attrs={'class': 'form-control'}),
            'to_node': forms.Select(attrs={'class': 'form-control'}),
            'label': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Edge label (e.g., a, b, c)'
            })
        }
    
    def __init__(self, *args, **kwargs):
        graph = kwargs.pop('graph', None)
        super().__init__(*args, **kwargs)
        
        if graph:
            self.fields['from_node'].queryset = Node.objects.filter(graph=graph)
            self.fields['to_node'].queryset = Node.objects.filter(graph=graph)


# Create formsets for managing multiple nodes and edges
NodeFormSet = inlineformset_factory(
    ControlFlowGraph,
    Node,
    form=NodeForm,
    extra=1,
    can_delete=True,
    fields=['node_id', 'label']
)

EdgeFormSet = inlineformset_factory(
    ControlFlowGraph,
    Edge,
    form=EdgeForm,
    extra=1,
    can_delete=True,
    fields=['from_node', 'to_node', 'label']
)