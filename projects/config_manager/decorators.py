import functools

def on_demand_copy(func):
    @functools.wraps(func)
    def wrapper(instance, *args, **kwargs):
        # Check the 'is_dirty' flag on the object
        if not getattr(instance, 'is_dirty', True):
            print("\n[OPTIMIZATION] >>> Data unchanged. Returning existing reference. (C++ idle)")
            return instance
            
        print("\n[ACTION] >>> Data modified! Triggering C++ Rule of Three logic...")
        # Call the actual function (which represents the C++ bridge)
        new_instance = func(instance, *args, **kwargs)
        
        # After a successful copy, the new object starts as 'clean'
        new_instance.is_dirty = False
        # The original object is also now 'clean' since it has been synced
        instance.is_dirty = False
        
        return new_instance
    return wrapper