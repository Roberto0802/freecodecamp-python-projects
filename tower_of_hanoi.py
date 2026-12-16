def hanoi_solver(n):
    # Initialize the three rods. The first rod has disks n down to 1.
    rods = {
        'A': list(range(n, 0, -1)),
        'B': [],
        'C': []
    }
    
    moves_log = []

    # Helper function to log the current state of the rods
    def log_state():
        moves_log.append(f"{rods['A']} {rods['B']} {rods['C']}")

    # Recursive function to move disks
    def move_disks(disks, source, target, auxiliary):
        if disks == 1:
            # Move the top disk from source to target
            disk = rods[source].pop()
            rods[target].append(disk)
            log_state()
            return
            
        # Step 1: Move n-1 disks from source to auxiliary using target as buffer
        move_disks(disks - 1, source, auxiliary, target)
        
        # Step 2: Move the remaining largest disk from source to target
        disk = rods[source].pop()
        rods[target].append(disk)
        log_state()
        
        # Step 3: Move the n-1 disks from auxiliary to target using source as buffer
        move_disks(disks - 1, auxiliary, target, source)

    # Capture the initial state before any moves are made
    log_state()
    
    # Run the recursive solver to move all n disks from rod A to rod C
    move_disks(n, 'A', 'C', 'B')
    
    # Join all recorded states with a newline character
    return "\n".join(moves_log)
