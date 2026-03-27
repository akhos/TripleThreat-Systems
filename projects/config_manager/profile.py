from projects.config_manager.decorators import on_demand_copy

class Profile:
    def __init__(self, name, bio):
        self.name = name
        self.bio = bio
        self.is_dirty = True  # New objects start as "Dirty" (need to be saved/copied)

    def update_bio(self, new_bio):
        if self.bio != new_bio:
            self.bio = new_bio
            self.is_dirty = True # Mark as "Dirty" because data changed
            print(f"[PYTHON] Bio updated. System marked as DIRTY.")

    @on_demand_copy
    def clone(self):
        """SIMULATED C++ BRIDGE"""
        print(">>> [C++ ENGINE] Rule of Three: Allocating New Heap Memory...")
        print(">>> [C++ ENGINE] Rule of Three: Copying Bio Buffer...")
        # ToDo: call the compiled C++ library
        return Profile(self.name, self.bio)