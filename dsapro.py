import networkx as nx
import matplotlib.pyplot as plt
import itertools
import pandas as pd
import json
import os

# Function to add an edge to the graph
def add_edge(graph, node1, node2):
    if node1 not in graph:
        graph.add_node(node1)
    if node2 not in graph:
        graph.add_node(node2)
    graph.add_edge(node1, node2)

# Function to draw the graph
def draw_graph(G, title, L=[], V=[], vertex_cover=[]):
    graph = nx.Graph()
    # Add edges to the graph
    for i in G:
        for j in G[i]:
            node1, node2 = i, j
            add_edge(graph, node1, node2)
    plt.title(title)
    pos = nx.spring_layout(graph)  # Positions for all nodes
    # Draw the graph with nodes, labels, and vertex cover highlighted
    nx.draw(graph, pos, with_labels=True, node_color='lightblue', node_size=500)
    nx.draw_networkx_nodes(graph, pos, nodelist=vertex_cover, node_color='red', node_size=500)
    plt.show()

# Function to check if a given set of vertices is a vertex cover
def is_vertex_cover(graph, vertices):
    for edge in graph.edges():
        u, v = edge
        if u not in vertices and v not in vertices:
            return False
    return True

# Function to find a vertex cover of a given size
def find_vertex_cover(graph, size):
    vertices = list(graph.nodes())
    # Check all possible combinations of vertices of given size
    for subset in itertools.combinations(vertices, size):
        if is_vertex_cover(graph, subset):
            return subset
    return None

# Function to read data from a CSV file into a list
def read_csv_to_list(filename):
    try:
        df = pd.read_csv(filename)
        # Check for missing or unexpected values
        if df.isnull().values.any():
            raise ValueError("CSV file contains missing values.")
        # Check for unexpected data types or formats
        # (You can customize this based on your specific requirements)
        # Example: if df['Column_Name'].dtype != expected_dtype:
        #            raise ValueError("Unexpected data type in CSV file.")
        data_list = df.values.tolist()
        return data_list
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading {filename}: {e}")
    return None

# Main part of the code
filename = 'input_data.csv'  # Default filename
if not os.path.isfile(filename):
    print(f"Error: File '{filename}' not found.")
else:
    edges = read_csv_to_list(filename)
    if edges is None:
        print("Unable to read data from the file.")
    else:
        vertices=[]
        for i in edges:
            vertices.append(i[0])
            vertices.append(i[1])
        vertices=list(set(vertices))
        # Create input and output graphs
        graph_input = nx.Graph()
        for edge in edges:
            add_edge(graph_input, edge[0], edge[1])

        graph_output = nx.Graph()
        for edge in edges:
            add_edge(graph_output, edge[0], edge[1])

        # Draw the input graph
        draw_graph(graph_input, "The Input Graph")

        # Get user input for the size of the independent set
        k = int(input("Enter the size k for independent set: "))

        # Finding the vertex cover of size |V| - k
        vertex_cover = find_vertex_cover(graph_output, len(graph_output.nodes()) - k)
        V = len(graph_input.nodes())

        # Check if vertex cover is found
        if vertex_cover:
            print(f"Vertex cover of size {len(graph_input.nodes()) - k} found: {vertex_cover}")
            print("The red color represents the vertex cover and blue color represents the independent set.")
            # Find the independent set
            independent_set = [node for node in graph_input.nodes() if node not in vertex_cover]
            print(f"The vertex cover of {V} - {k} does satisfy")
            print(f"Therefore, Independent set of size {k} found: {independent_set}")
            # Draw the output graph with highlighted vertex cover
            draw_graph(graph_output, "The Output Graph", vertex_cover=vertex_cover)
        else:
            print(f"The vertex cover of {V} - {k} does not satisfy")
            print(f"Therefore, No independent set of size {k} found.")

        # Convert graph data to JSON
        li=[]
        for i in vertices:
            dec={}
            dec["id"]=i
            if i in independent_set:
                dec["group"]=2
            else:
                dec["group"]=1
            li.append(dec)
            dec={}
            dec["id"]=str(i)
            if i in vertex_cover:
                dec["group"]=3
            else:
                dec["group"]=1
            li.append(dec)
        edg=[]
        for edge in graph_input.edges():
            dec={}
            u,v=edge
            dec["source"]=u
            dec["target"]=v
            dec["value"]=1
            edg.append(dec)
            dec={}
            dec["source"]=v
            dec["target"]=u
            dec["value"]=1
            edg.append(dec)
        for edge in graph_output.edges():
            dec={}
            u,v=edge
            dec["source"]=str(u)
            dec["target"]=str(v)
            dec["value"]=1
            edg.append(dec)
            dec={}
            dec["source"]=str(v)
            dec["target"]=str(u)
            dec["value"]=1
            edg.append(dec)

        ds={}
        ds["nodes"]=li
        ds["links"]=edg

        jsonFilePath = r'nodandedg.json'
        with open(jsonFilePath, 'w', encoding='utf-8') as jsonf:
            jsonf.write(json.dumps(ds, indent=4))
