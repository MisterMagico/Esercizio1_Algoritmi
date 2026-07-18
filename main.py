import random
import time
import math
import gc
import matplotlib.pyplot as plt
import forests
import lists

def graph_generator(V, E):
    Max = (V * (V - 1)) // 2
    if E > Max:
        raise ValueError(f"Cannot insert {E} edges. The maximum limit for {V} nodes is {Max}.")

    density = E / Max
    if density > 0.5:
        raise ValueError("excessive density, reduce the number of edges")

    G = [set() for _ in range(V + 1)]
    current_edges = 0

    while current_edges < E:
        x = random.randint(1, V)
        y = random.randint(1, V)

        if x == y:
            continue
        if x in G[y]:
            continue

        G[x].add(y)
        G[y].add(x)
        current_edges += 1

    return G

def basic_lists_connected_components(G):
    V = len(G) - 1
    nodes_array = [None] * (V + 1)
    for i in range(1, V + 1):
        nodes_array[i] = lists.make_set(i)

    for i in range(1, V + 1):
        for j in G[i]:
            if j > i:
                if lists.find_set(nodes_array[i]) != lists.find_set(nodes_array[j]):
                    lists.basic_union(nodes_array[i], nodes_array[j])

    return nodes_array            

def heuristic_lists_connected_components(G):
    V = len(G) - 1
    nodes_array = [None] * (V + 1)
    for i in range(1, V + 1):
        nodes_array[i] = lists.make_set(i)

    for i in range(1, V + 1):
        for j in G[i]:
            if j > i:
                if lists.find_set(nodes_array[i]) != lists.find_set(nodes_array[j]):
                    lists.heuristic_union(nodes_array[i], nodes_array[j])

    return nodes_array            

def forests_connected_components(G):
    V = len(G) - 1
    nodes_array = [None] * (V + 1)
    for i in range(1, V + 1):
        nodes_array[i] = forests.make_set(i)

    for i in range(1, V + 1):
        for j in G[i]:
            if j > i:
                if forests.find_set(nodes_array[i]) != forests.find_set(nodes_array[j]):
                    forests.union(nodes_array[i], nodes_array[j])
                
    return nodes_array

if __name__ == "__main__":
    v_numbers = list(range(10000, 200001, 10000))

    basic_times = []
    heuristic_times = []
    forests_times = []

    print("E = VlogV")
    print(f"{'Vertex':7} | {'Edges':7} | {'Basic Lists':12} | {'Heuristic Lists':16} | {'Forests':9}")
    print("-" * 63)

    for V in v_numbers:
        E = V * (V.bit_length() - 1)
        G = graph_generator(V, E)

        gc.disable()
        start = time.perf_counter()
        basic_lists_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        basic_lists_time = end - start
        basic_times.append(basic_lists_time)
        gc.collect()

        gc.disable()
        start = time.perf_counter()
        heuristic_lists_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        heuristic_lists_time = end - start
        heuristic_times.append(heuristic_lists_time)
        gc.collect()
        
        gc.disable()
        start = time.perf_counter()
        forests_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        forests_time = end - start
        forests_times.append(forests_time)
        gc.collect()

        print(f"{V:7} | {E:7} | {basic_lists_time:11.4f}s | {heuristic_lists_time:15.4f}s | {forests_time:8.4f}s")

    plt.figure(figsize=(10, 6)) # Imposta la dimensione dell'immagine

    # Crea le curve: X = v_numbers, Y = liste dei tempi
    plt.plot(v_numbers, basic_times, label='Basic Lists', marker='o')
    plt.plot(v_numbers, heuristic_times, label='Heuristic Lists', marker='s')
    plt.plot(v_numbers, forests_times, label='Forests', marker='^')

    # Modifica Estetica
    plt.title('Tempi di esecuzione (E = VlogV)')
    plt.xlabel('Numero di Nodi (V)')
    plt.ylabel('Tempo (secondi)')
    plt.grid(True)
    plt.legend()

    plt.savefig('grafico_densita_alta.png')
    plt.close()

    basic_times = []
    heuristic_times = []
    forests_times = []

    print("E = 5V")
    print(f"{'Vertex':7} | {'Edges':7} | {'Basic Lists':12} | {'Heuristic Lists':16} | {'Forests':9}")
    print("-" * 63)

    for V in v_numbers:
        E = V * 5
        G = graph_generator(V, E)

        gc.disable()
        start = time.perf_counter()
        basic_lists_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        basic_lists_time = end - start
        basic_times.append(basic_lists_time)
        gc.collect()

        gc.disable()
        start = time.perf_counter()
        heuristic_lists_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        heuristic_lists_time = end - start
        heuristic_times.append(heuristic_lists_time)
        gc.collect()

        gc.disable()
        start = time.perf_counter()
        forests_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        forests_time = end - start
        forests_times.append(forests_time)
        gc.collect()

        print(f"{V:7} | {E:7} | {basic_lists_time:11.4f}s | {heuristic_lists_time:15.4f}s | {forests_time:8.4f}s")

    plt.figure(figsize=(10, 6)) # Imposta la dimensione dell'immagine

    # Crea le curve: X = v_numbers, Y = liste dei tempi
    plt.plot(v_numbers, basic_times, label='Basic Lists', marker='o')
    plt.plot(v_numbers, heuristic_times, label='Heuristic Lists', marker='s')
    plt.plot(v_numbers, forests_times, label='Forests', marker='^')

    # Modifica Estetica
    plt.title('Tempi di esecuzione (E = 5V)')
    plt.xlabel('Numero di Nodi (V)')
    plt.ylabel('Tempo (secondi)')
    plt.grid(True)
    plt.legend()

    plt.savefig('grafico_densita_media.png')
    plt.close()

    basic_times = []
    heuristic_times = []
    forests_times = []

    print("E = V")
    print(f"{'Vertex':7} | {'Edges':7} | {'Basic Lists':12} | {'Heuristic Lists':16} | {'Forests':9}")
    print("-" * 63)

    for V in v_numbers:
        E = V
        G = graph_generator(V, E)

        gc.disable()
        start = time.perf_counter()
        basic_lists_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        basic_lists_time = end - start
        basic_times.append(basic_lists_time)
        gc.collect()

        gc.disable()
        start = time.perf_counter()
        heuristic_lists_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        heuristic_lists_time = end - start
        heuristic_times.append(heuristic_lists_time)
        gc.collect()

        gc.disable()
        start = time.perf_counter()
        forests_connected_components(G)
        end = time.perf_counter()
        gc.enable()

        forests_time = end - start
        forests_times.append(forests_time)
        gc.collect()

        print(f"{V:7} | {E:7} | {basic_lists_time:11.4f}s | {heuristic_lists_time:15.4f}s | {forests_time:8.4f}s")

    plt.figure(figsize=(10, 6)) # Imposta la dimensione dell'immagine

    # Crea le curve: X = v_numbers, Y = liste dei tempi
    plt.plot(v_numbers, basic_times, label='Basic Lists', marker='o')
    plt.plot(v_numbers, heuristic_times, label='Heuristic Lists', marker='s')
    plt.plot(v_numbers, forests_times, label='Forests', marker='^')

    # Modifica Estetica
    plt.title('Tempi di esecuzione (E = V)')
    plt.xlabel('Numero di Nodi (V)')
    plt.ylabel('Tempo (secondi)')
    plt.grid(True)
    plt.legend()

    plt.savefig('grafico_densita_bassa.png')
    plt.close()        


