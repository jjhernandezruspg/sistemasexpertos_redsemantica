# librerias para proyecto
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# listas de relaciones
relaciones = [
    ("Inteligencia Artificial", "Introducción a la IA"),
    ("Introducción a la IA", "Definición de IA"),
    ("Introducción a la IA", "Historia de la IA"),
    ("Introducción a la IA", "Enfoques de IA"),
    ("Enfoques de IA", "De arriba hacia abajo / Simbólico"),
    ("Enfoques de IA", "De abajo hacia arriba / Neuronal"),
    ("Enfoques de IA", "Evolutivo"),
    ("Enfoques de IA", "IA Sinérgica / Emergente"),
    ("Introducción a la IA", "Microsoft Escuela de IA"),

    ("Inteligencia Artificial", "IA Simbólica"),
    ("IA Simbólica", "Representación del Conocimiento"),
    ("IA Simbólica", "Sistemas Expertos"),
    ("IA Simbólica", "Ontologías"),
    ("IA Simbólica", "Web Semántica"),

    ("Inteligencia Artificial", "Redes Neuronales"),
    ("Redes Neuronales", "Perceptrón"),
    ("Redes Neuronales", "Redes Multicapa"),
    ("Redes Neuronales", "Introducción a Frameworks"),
    ("Introducción a Frameworks", "PyTorch"),
    ("Introducción a Frameworks", "TensorFlow"),
    ("Introducción a Frameworks", "Sobreajuste"),

    ("Inteligencia Artificial", "Visión por Computador"),
    ("Visión por Computador", "En MS Learn (VC)"),
    ("En MS Learn (VC)", "Fundamentos de IA: Explorando Visión por Computador"),
    ("En MS Learn (VC)", "VC con PyTorch"),
    ("En MS Learn (VC)", "VC con TensorFlow"),
    ("Visión por Computador", "Introducción a VC con OpenCV"),
    ("Visión por Computador", "Redes Convolucionales"),
    ("Redes Convolucionales", "Arquitecturas CNN"),
    ("Visión por Computador", "Aprendizaje por Transferencia"),
    ("Aprendizaje por Transferencia", "Trucos de Entrenamiento"),
    ("Visión por Computador", "Autoencoders y VAEs"),
    ("Visión por Computador", "Redes Generativas Antagónicas"),
    ("Visión por Computador", "Transferencia de Estilo"),
    ("Visión por Computador", "Detección de Objetos"),
    ("Visión por Computador", "Segmentación"),

    ("Inteligencia Artificial", "Procesamiento de Lenguaje Natural"),
    ("Procesamiento de Lenguaje Natural", "En MS Learn (PLN)"),
    ("En MS Learn (PLN)", "Fundamentos de IA: Explorando PLN"),
    ("En MS Learn (PLN)", "PLN con PyTorch"),
    ("En MS Learn (PLN)", "PLN con TensorFlow"),
    ("Procesamiento de Lenguaje Natural", "Representación de Texto"),
    ("Representación de Texto", "Bolsa de Palabras"),
    ("Representación de Texto", "TF/IDF"),
    ("Procesamiento de Lenguaje Natural", "Embeddings Semánticos"),
    ("Embeddings Semánticos", "Word2Vec"),
    ("Embeddings Semánticos", "GloVE"),
    ("Procesamiento de Lenguaje Natural", "Modelado de Lenguaje"),
    ("Procesamiento de Lenguaje Natural", "Redes Neuronales Recurrentes"),
    ("Redes Neuronales Recurrentes", "LSTM"),
    ("Redes Neuronales Recurrentes", "GRU"),
    ("Procesamiento de Lenguaje Natural", "Redes Recurrentes Generativas"),
    ("Procesamiento de Lenguaje Natural", "Transformers y BERT"),
    ("Procesamiento de Lenguaje Natural", "Reconocimiento de Entidades Nombradas"),
    ("Procesamiento de Lenguaje Natural", "Generación de Texto y GPT"),

    ("Inteligencia Artificial", "Otras Técnicas"),
    ("Otras Técnicas", "Algoritmos Genéticos"),
    ("Otras Técnicas", "Aprendizaje por Refuerzo Profundo"),
    ("Otras Técnicas", "Sistemas Multi-Agente"),

    ("Inteligencia Artificial", "Ética de la IA"),
    ("Ética de la IA", "MS Learn sobre IA Responsable"),

    ("Inteligencia Artificial", "Extras"),
    ("Extras", "Redes Multimodales"),
    ("Redes Multimodales", "CLIP"),
    ("Redes Multimodales", "DALL-E"),
    ("Redes Multimodales", "VQ-GAN"),
]

# iniciar grafo
G = nx.DiGraph()
G.add_edges_from(relaciones)

# buscar concepto
def obtener_subgrafo_y_niveles(root):
    if root not in G.nodes:
        raise ValueError(f"El concepto '{root}' no existe en la red.")
    niveles = {root: 0}
    orden_por_nivel = {0: [root]}
    q = deque([root])
    while q:
        u = q.popleft()
        for v in G.successors(u):
            if v not in niveles:
                niveles[v] = niveles[u] + 1
                orden_por_nivel.setdefault(niveles[v], []).append(v)
                q.append(v)
    sub_nodos = list(niveles.keys())
    subG = G.subgraph(sub_nodos).copy()
    return subG, niveles, orden_por_nivel

# orden de jerarquias
def layout_por_niveles(orden_por_nivel, x_spacing=2.5, y_spacing=2.0):
    pos = {}
    for nivel, nodes in orden_por_nivel.items():
        n = len(nodes)
        for i, node in enumerate(nodes):
            x = (i - (n - 1) / 2) * x_spacing
            y = -nivel * y_spacing
            pos[node] = (x, y)
    return pos

# mostrar el grafo, se crea una imagen
def mostrar_subgrafo(root, guardar_png=True, filename="subgrafo.png"):
    subG, niveles, orden_por_nivel = obtener_subgrafo_y_niveles(root)
    pos = layout_por_niveles(orden_por_nivel)
    cmap = plt.cm.get_cmap("Set3", max(niveles.values()) + 1)
    node_colors = [cmap(niveles[n]) for n in subG.nodes()]
    plt.figure(figsize=(14, 8))
    nx.draw_networkx_nodes(subG, pos, node_size=2000, node_color=node_colors)
    nx.draw_networkx_labels(subG, pos, font_size=8, font_weight="bold")
    nx.draw_networkx_edges(subG, pos, arrows=True, arrowsize=15, edge_color="#444444")
    plt.title(f"Subgrafo desde '{root}'", fontsize=12)
    plt.axis('off')
    if guardar_png:
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Imagen guardada en '{filename}'")
    plt.show()

# evento principal
if __name__ == "__main__":
    concepto_usuario = input("Ingrese un concepto clave (en español): ").strip()
    try:
        mostrar_subgrafo(concepto_usuario, guardar_png=True)
    except ValueError as e:
        print(e)
