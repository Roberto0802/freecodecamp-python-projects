class HashTable:
    def __init__(self):
        # Initialize collection attribute to an empty dictionary
        self.collection = {}

    def hash(self, key_string):
        # Compute the sum of the Unicode (ASCII) values of each character
        return sum(ord(char) for char in key_string)

    def add(self, key, value):
        hashed_key = self.hash(key)
        
        # If the hash index doesn't exist, create an empty nested dictionary
        if hashed_key not in self.collection:
            self.collection[hashed_key] = {}
            
        # Store or update the key-value pair inside the nested dictionary
        self.collection[hashed_key][key] = value

    def remove(self, key):
        hashed_key = self.hash(key)
        
        # Confirm if the hash index and the specific key exist in the collection
        if hashed_key in self.collection and key in self.collection[hashed_key]:
            del self.collection[hashed_key][key]
            
            # Clean up the parent index if the nested dictionary becomes empty
            if not self.collection[hashed_key]:
                del self.collection[hashed_key]

    def lookup(self, key):
        hashed_key = self.hash(key)
        
        # Safely access the nested dictionary and return the value or None
        if hashed_key in self.collection and key in self.collection[hashed_key]:
            return self.collection[hashed_key][key]
        return None
