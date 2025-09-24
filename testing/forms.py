from django import forms
from django.forms import inlineformset_factory
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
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


class CustomUserCreationForm(UserCreationForm):
    """
    Custom sign-up form with additional styling and email field.
    """
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your email'
    }))
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter username'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class CustomAuthenticationForm(AuthenticationForm):
    """
    Custom sign-in form with additional styling.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter username'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter password'
        })