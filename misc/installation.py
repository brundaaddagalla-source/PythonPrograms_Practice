import pip
pip.main(['install', 'graphviz'])

import graphviz

# Setting the Graphviz path manually
import os
os.environ["PATH"] += os.pathsep + r"C:\Users\Hp\Downloads\windows_10_cmake_Release_Graphviz-12.2.1-win64.zip\Graphviz-12.2.1-win64\bin"

# Creating a new flowchart
flowchart = graphviz.Digraph(format='png')

# Adding nodes to the flowchart
flowchart.node('A', 'Start', shape='oval')
flowchart.node('B', 'Read set1, set2', shape='parallelogram')
flowchart.node('C', 'Initialize pairs = []', shape='rectangle')
flowchart.node('D', 'for each str1 in set1:', shape='diamond')
flowchart.node('E', 'for each str2 in set2:', shape='diamond')
flowchart.node('F', 'if str1 + str2 contains 26 letters', shape='diamond')
flowchart.node('G', 'Add pair to pairs', shape='rectangle')
flowchart.node('H', 'Print total pairs', shape='parallelogram')
flowchart.node('I', 'Print each pair', shape='parallelogram')
flowchart.node('J', 'Stop', shape='oval')

# Adding edges to the flowchart
flowchart.edge('A', 'B')
flowchart.edge('B', 'C')
flowchart.edge('C', 'D')
flowchart.edge('D', 'E', label='True')
flowchart.edge('E', 'F', label='True')
flowchart.edge('F', 'G', label='True')
flowchart.edge('G', 'E')
flowchart.edge('F', 'E', label='False')
flowchart.edge('E', 'D', label='False')
flowchart.edge('D', 'H', label='False')
flowchart.edge('H', 'I')
flowchart.edge('I', 'J')

# Render the flowchart
flowchart_path = 'C:/Users/YourUsername/Desktop/complete_pairs_flowchart'
flowchart.render(flowchart_path)

print("Flowchart generated successfully!")


# Adding edges to the flowchart
flowchart.edge('A', 'B')
flowchart.edge('B', 'C')
flowchart.edge('C', 'D')
flowchart.edge('D', 'E', label='True')
flowchart.edge('E', 'F', label='True')
flowchart.edge('F', 'G', label='True')
flowchart.edge('G', 'E')
flowchart.edge('F', 'E', label='False')
flowchart.edge('E', 'D', label='False')
flowchart.edge('D', 'H', label='False')
flowchart.edge('H', 'I')
flowchart.edge('I', 'J')

# Render the flowchart
flowchart_path = '/mnt/data/complete_pairs_flowchart'
flowchart.render(flowchart_path)

flowchart_path += '.png'
