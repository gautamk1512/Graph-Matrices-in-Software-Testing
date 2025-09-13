from django.contrib import admin
from .models import ControlFlowGraph, Node, Edge


class NodeInline(admin.TabularInline):
    model = Node
    extra = 1
    fields = ('node_id', 'label')


class EdgeInline(admin.TabularInline):
    model = Edge
    extra = 1
    fields = ('from_node', 'to_node', 'label')
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name in ['from_node', 'to_node']:
            if hasattr(request, '_obj_'):
                kwargs['queryset'] = Node.objects.filter(graph=request._obj_)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(ControlFlowGraph)
class ControlFlowGraphAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_nodes_count', 'get_edges_count', 'created_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [NodeInline, EdgeInline]
    
    def get_form(self, request, obj=None, **kwargs):
        request._obj_ = obj
        return super().get_form(request, obj, **kwargs)


@admin.register(Node)
class NodeAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'graph', 'node_id', 'label')
    list_filter = ('graph',)
    search_fields = ('label', 'graph__name')
    ordering = ('graph', 'node_id')


@admin.register(Edge)
class EdgeAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'graph', 'label')
    list_filter = ('graph', 'label')
    search_fields = ('label', 'graph__name')
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name in ['from_node', 'to_node']:
            if 'graph' in request.GET:
                kwargs['queryset'] = Node.objects.filter(graph_id=request.GET['graph'])
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
