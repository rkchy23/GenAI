"""
03_knowledge_graph_and_semantic_memory.py

Demonstrates Knowledge Graph Storage and Semantic Memory Traversal:
- Stores memory as Nodes (Entities) and Typed Edges (Relationships).
- Performs multi-hop relational path reasoning (User -> PREFERS -> Brand -> LOCATED_IN -> City).
"""

from typing import List, Dict, Set, Optional, Tuple


class GraphNode:
    def __init__(self, node_id: str, label: str):
        self.node_id = node_id
        self.label = label

    def __repr__(self):
        return f"Node({self.node_id}:{self.label})"


class GraphEdge:
    def __init__(self, source_id: str, relationship: str, target_id: str):
        self.source_id = source_id
        self.relationship = relationship
        self.target_id = target_id

    def __repr__(self):
        return f"Edge({self.source_id} -[{self.relationship}]-> {self.target_id})"


class KnowledgeGraphMemory:
    """
    Implements a Knowledge Graph Memory Store enabling explicit relational inference.
    """
    def __init__(self):
        self.nodes: Dict[str, GraphNode] = {}
        self.edges: List[GraphEdge] = []

    def add_node(self, node_id: str, label: str):
        if node_id not in self.nodes:
            self.nodes[node_id] = GraphNode(node_id, label)

    def add_triplet(self, subject_id: str, subject_label: str, relationship: str, object_id: str, object_label: str):
        self.add_node(subject_id, subject_label)
        self.add_node(object_id, object_label)
        
        # Check if edge already exists
        for e in self.edges:
            if e.source_id == subject_id and e.relationship == relationship and e.target_id == object_id:
                return
        
        edge = GraphEdge(subject_id, relationship, object_id)
        self.edges.append(edge)
        print(f"  [GRAPH TRIPLET INGESTED] {subject_id} -[{relationship}]-> {object_id}")

    def multi_hop_search(self, start_user_id: str, target_city_id: str) -> List[Tuple[str, str]]:
        """
        Traverses paths: User -> PREFERS -> Hotel -> LOCATED_IN -> TargetCity
        """
        print(f"\n--- Multi-Hop Graph Traversal Inference ---")
        print(f"Goal: Find preferred hotel for User '{start_user_id}' in City '{target_city_id}'")

        # Step 1: Find all hotels preferred by User
        preferred_hotels = []
        for e in self.edges:
            if e.source_id == start_user_id and e.relationship == "PREFERS":
                preferred_hotels.append(e.target_id)

        print(f"  Hop 1 (User -> PREFERS): Found preferred entities: {preferred_hotels}")

        # Step 2: Traverse from preferred hotels to target city
        matched_paths = []
        for hotel_id in preferred_hotels:
            for e in self.edges:
                if e.source_id == hotel_id and e.relationship == "LOCATED_IN" and e.target_id == target_city_id:
                    matched_paths.append((hotel_id, target_city_id))
                    print(f"  Hop 2 ({hotel_id} -> LOCATED_IN -> {target_city_id}): MATCH FOUND!")

        return matched_paths


def run_graph_demo():
    kg = KnowledgeGraphMemory()

    print("=" * 65)
    print("DEMO: Knowledge Graph Storage & Multi-Hop Inference")
    print("=" * 65)

    print("\n1. Ingesting Semantic Memory Triplets:")
    # Fact 1: User Alex prefers Hilton
    kg.add_triplet("User_Alex", "User", "PREFERS", "Hotel_Hilton", "HotelBrand")
    # Fact 2: Hilton is located in London
    kg.add_triplet("Hotel_Hilton", "HotelBrand", "LOCATED_IN", "City_London", "City")
    # Fact 3: User Alex prefers Marriott
    kg.add_triplet("User_Alex", "User", "PREFERS", "Hotel_Marriott", "HotelBrand")
    # Fact 4: Marriott is located in Paris
    kg.add_triplet("Hotel_Marriott", "HotelBrand", "LOCATED_IN", "City_Paris", "City")

    # Perform Multi-Hop Inference Query: User Alex wants a hotel in London
    matches = kg.multi_hop_search("User_Alex", "City_London")

    if matches:
        print("\nINFERRED AGENT RECOMMENDATION:")
        for hotel, city in matches:
            print(f"  --> Recommending '{hotel}' because User Alex PREFERS it and it is LOCATED IN '{city}'.")
    else:
        print("No relational path found.")

    print("\n--> Knowledge Graph Reasoning Demo Complete!\n")


if __name__ == "__main__":
    run_graph_demo()
