"""
02_mas_architectures_centralized_decentralized_hybrid.py
--------------------------------------------------------
Implementation of Centralized, Decentralized, and Hybrid MAS Architectures.
"""

# --- 1. CENTRALIZED ARCHITECTURE ---
class CentralizedController:
    def __init__(self, worker_names):
        self.workers = worker_names

    def process_request(self, user_query):
        print("\n[Centralized MAS] Central Controller receives query:", user_query)
        print("  [Controller]: Aggregating global state and dispatching commands...")
        for w in self.workers:
            print(f"  -> Dispatched instruction to Worker '{w}'")
        print("  [Controller]: Synthesized final output from all workers.")


# --- 2. DECENTRALIZED ARCHITECTURE ---
class PeerAgent:
    def __init__(self, name):
        self.name = name

    def receive_peer_msg(self, sender, msg):
        print(f"  [{self.name}]: Received peer message from '{sender}': '{msg}'")

    def send_peer_msg(self, target_agent, msg):
        print(f"  [{self.name}]: Sending peer message to '{target_agent.name}'...")
        target_agent.receive_peer_msg(self.name, msg)


# --- 3. HYBRID ARCHITECTURE ---
class HybridCoordinator:
    def __init__(self, returns_agent, shipping_agent):
        self.returns_agent = returns_agent
        self.shipping_agent = shipping_agent

    def handle_customer_request(self, query):
        print("\n[Hybrid MAS] Strategic Coordinator processing customer request:", query)
        print("  [Coordinator]: Decomposing request into sub-tasks (Returns & Shipping)...")
        
        # Sub-task 1: Returns
        ret_status = self.returns_agent.process_return("Order_1001")
        
        # Sub-task 2: Shipping (Communicates directly with Returns Agent for package dimensions)
        pkg_dims = self.returns_agent.get_package_dimensions("Order_1001")
        ship_quote = self.shipping_agent.calculate_shipping("Germany", pkg_dims)
        
        # Coordinator Synthesis
        final_ans = f"Return Status: {ret_status} | International Shipping to Germany: {ship_quote}"
        print(f"  [Coordinator Synthesis]: '{final_ans}'")
        return final_ans


class HybridReturnsAgent:
    def process_return(self, order_id):
        print(f"  [Returns Agent]: Interacting with ERP to process return for {order_id}...")
        return "APPROVED"

    def get_package_dimensions(self, order_id):
        print(f"  [Returns Agent -> Peer Data Share]: Package weight = 2.5kg, dimensions = 30x20x10cm")
        return {"weight": 2.5, "dims": "30x20x10"}


class HybridShippingAgent:
    def calculate_shipping(self, destination, pkg_dims):
        print(f"  [Shipping Agent]: Calling 3rd-party logistics API for destination '{destination}'...")
        return "$24.50 (5-7 business days)"


if __name__ == "__main__":
    print("=" * 60)
    print("MAS ARCHITECTURES: CENTRALIZED, DECENTRALIZED, HYBRID")
    print("=" * 60)

    # 1. Centralized Architecture
    central = CentralizedController(["Worker_A", "Worker_B"])
    central.process_request("Process assembly line batch #42")

    # 2. Decentralized Architecture
    print("\n[Decentralized MAS] Peer-to-peer autonomous collaboration:")
    peer_a = PeerAgent("Peer_A")
    peer_b = PeerAgent("Peer_B")
    peer_a.send_peer_msg(peer_b, "I am overloaded. Can you take section 3?")

    # 3. Hybrid Architecture
    ret_agent = HybridReturnsAgent()
    ship_agent = HybridShippingAgent()
    hybrid_coord = HybridCoordinator(ret_agent, ship_agent)
    hybrid_coord.handle_customer_request("Return order #1001 and ship to Germany")
