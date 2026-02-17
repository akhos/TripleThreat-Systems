
class Validator:
# Use Type Annotations for constants
    MIN_PORT: int = 0
    MAX_PORT: int = 65535
    MIN_NAME_LEN: int = 3

    def __init__(self, conf):
        self.conf = conf

    def len_valid(self):
        name_len = len(self.conf.get('name', ''))
        return name_len > self.MIN_NAME_LEN


    def port_in_range(self):
        port = self.conf.get('port')
        return (port is not None and port > self.MIN_PORT and port < self.MAX_PORT)

    def name_type_valid(self):
        name = self.conf.get('name')
        return isinstance(name, str)

    def validate(self):
        if not self.port_in_range():
            print("Port out of range")
            return False
        
        if not self.name_type_valid():
            print("Name must be string")
            return False
        
        if not self.len_valid():
            print("Name too short")
            return False
            
        return True
    
    def return_conf(self):
        return self.conf

    