import heapq

def min_cost_to_connect_cables(cables):
    # If there is one or no cable, no cost is incurred
    if len(cables) <= 1:
        return 0
    
    # Create a heap from the existing list of cables (min-heap)
    heapq.heapify(cables)
    
    total_cost = 0
    
    # While there is more than one cable in the heap
    while len(cables) > 1:
        # Extract the two smallest cables
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        # Calculate the cost of connecting them
        current_connection_cost = first + second
        total_cost += current_connection_cost
        
        # Push the new combined cable back into the heap
        heapq.heappush(cables, current_connection_cost)
        
    return total_cost

# Example usage:
cables = [4, 3, 2, 6]
# The order of connection will be:
# 1. 2 + 3 = 5 (cost 5). Cables: [4, 6, 5] -> sorted as [4, 5, 6]
# 2. 4 + 5 = 9 (cost 9). Cables: [6, 9]
# 3. 6 + 9 = 15 (cost 15). Cables: [15]
# Total cost: 5 + 9 + 15 = 29

print("Minimum cost to connect cables:", min_cost_to_connect_cables(cables))