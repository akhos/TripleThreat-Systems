#ifndef CONFIG_HPP
#define CONFIG_HPP

#include <string>
class Config {
private:
    // These are 'const' member variables. 
    // They MUST be initialized when the object is created and can NEVER change.
    const int port;
    const std::string name;

public:

    Config(int p, std::string n) : port(p), name(n) {}

    int getPort() const { 
        return port; 
    }

    std::string getName() const { 
        return name; 
    }
};

#endif