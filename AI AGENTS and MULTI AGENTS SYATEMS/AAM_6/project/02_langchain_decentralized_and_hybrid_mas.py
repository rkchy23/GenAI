"""
02_langchain_decentralized_and_hybrid_mas.py
---------------------------------------------
Implementation of Decentralized Peer-Forwarding MAS and Hybrid MAS.
"""

# --- 1. DECENTRALIZED PEER FORWARDING MAS ---
class DecentralizedPeerAgent:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty
        self.peers = {}

    def set_peers(self, peer_dict):
        self.peers = peer_dict

    def handle_request(self, query, sender=None):
        print(f"  [{self.name}]: Inspecting query '{query}' (Sender: {sender or 'User'})...")
        if self.specialty in query.lower():
            print(f"  [{self.name}]: I have the expertise! Resolving query...")
            return f"[{self.name} Output]: Answer for '{query}'"
        else:
            # Forward to matching peer
            for domain, peer_obj in self.peers.items():
                if domain in query.lower():
                    print(f"  [{self.name}]: Cannot resolve. Peer-forwarding query to '{peer_obj.name}'...")
                    return peer_obj.handle_request(query, sender=self.name)
            # Fallback
            print(f"  [{self.name}]: No exact peer match found. Providing general assistance.")
            return f"[{self.name} Fallback]: Answered generally."


# --- 2. HYBRID MAS (ROUTER + PEER COLLABORATION) ---
class HybridOrchestrator:
    def __init__(self, product_agent, policy_agent):
        self.product_agent = product_agent
        self.policy_agent = policy_agent

    def handle_complex_request(self, query):
        print(f"\n[Hybrid Orchestrator] Initial route for query: '{query}'")
        # Step 1: Initial Route to Product Agent
        p_res = self.product_agent.process_product_part(query)
        
        # Step 2: Peer-to-Peer Collaboration between Product Agent & Policy Agent
        pol_res = self.product_agent.ask_peer_policy(self.policy_agent, query)
        
        # Step 3: Synthesis
        final_res = f"Unified Response: Product Specs = '{p_res}' | Policy Terms = '{pol_res}'"
        print(f"  [Hybrid Synthesis]: Delivery -> {final_res}")
        return final_res


class HybridProductAgent:
    def process_product_part(self, query):
        print("  [Product Agent]: Extracted product specification data.")
        return "Model Pro X1 (16GB RAM, 512GB SSD)"

    def ask_peer_policy(self, policy_agent_obj, query):
        print("  [Product Agent -> Direct Peer Message]: Requesting warranty info from Policy Agent...")
        return policy_agent_obj.get_warranty_terms(query)


class HybridPolicyAgent:
    def get_warranty_terms(self, query):
        print("  [Policy Agent]: Provided 2-Year International Warranty terms.")
        return "2-Year International Warranty Included"


if __name__ == "__main__":
    print("=" * 60)
    print("DECENTRALIZED & HYBRID MAS DEMONSTRATION")
    print("=" * 60)

    # 1. Decentralized Peer Forwarding Run
    print("\n[Decentralized MAS] Self-organizing peer query forwarding:")
    prod_peer = DecentralizedPeerAgent("Product_Peer", "product")
    pol_peer = DecentralizedPeerAgent("Policy_Peer", "policy")
    prod_peer.set_peers({"policy": pol_peer})
    pol_peer.set_peers({"product": prod_peer})

    # User query hits Product_Peer first, but requires Policy_Peer expertise
    prod_peer.handle_request("What is the return policy for orders?")

    # 2. Hybrid MAS Run
    h_prod = HybridProductAgent()
    h_pol = HybridPolicyAgent()
    hybrid_system = HybridOrchestrator(h_prod, h_pol)
    hybrid_system.handle_complex_request("Check specs and warranty for Model Pro X1")
