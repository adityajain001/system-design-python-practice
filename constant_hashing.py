import hashlib


class ConsistentHashing:
    def __init__(self, virtual_nodes=3):
        self.virtual_nodes = virtual_nodes
        self.nodePositions = {}
        self.nodeMappings = {}

    def hash_function(self, key):
        key_bytes = key.encode()                      # Turn "A#0" into bytes
        hex_digest = hashlib.sha256(key_bytes).hexdigest()  # Get the hash as hex text
        return int(hex_digest, 16)                   # Convert hex text to an integer
        

    def add_server(self, server_id,virtual_nodes = None):
        if virtual_nodes is None:
            virtual_nodes = self.virtual_nodes
        if server_id in self.nodePositions.keys():
            self.server_removal(server_id)
        self.nodePositions[server_id] = []
        for i in range(virtual_nodes):
            virtual_id = (f"{server_id}#{i}")
            position = self.hash_function(virtual_id)
            self.nodePositions[server_id].append(position)
            self.nodeMappings[position] = server_id  
            

    def request_lookup(self, request_key):
        position = self.hash_function(request_key)
        sorted_keys = sorted(self.nodeMappings.keys())
        if sorted_keys == []:
            return None
        #diff = -1
        for i in range(len(sorted_keys)):
            if sorted_keys[i]>position:
                return self.nodeMappings[sorted_keys[i]]
        return self.nodeMappings[sorted_keys[0]]

    def server_removal(self,server_id):
        if server_id in self.nodePositions:
            for position in self.nodePositions[server_id]:
                self.nodeMappings.pop(position)
            self.nodePositions.pop(server_id)
        else:
            return None

    def requests_count(self,count):
        if not isinstance(count,int) or count<=0:
            return "Invalid request"
        store = {}
        for key in self.nodePositions:
            store[key] = 0
        
        for i in range(count):
            
            store[self.request_lookup(f"request-{i}")]+=1
        
        return store



ring = ConsistentHashing()
#ring.add_server("A",5)
ring.add_server("A",200)
ring.add_server("B",200)
ring.add_server("C",200)
print (ring.requests_count(10000))
# print(ring.nodePositions.keys())
# print(ring.nodeMappings)

# ring.server_removal("B")

# print(ring.nodePositions.keys())
# print(ring.nodeMappings)