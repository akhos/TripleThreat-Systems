#include <iostream>
#include <fstream>
#include <string>
#include "Config.hpp" // Ensure you created this hpp file!

// ToDo: Update these paths to current folder
constexpr std::string_view CONFIG_FILE_PATH = "../../tests/config.txt";
constexpr std::string_view LOG_FILE_PATH = "../../tests/app.log";


// A simple helper function to log events
void logEvent(const std::string& eventType, const std::string& message) {
    std::ofstream logFile(LOG_FILE_PATH.data(), std::ios::app); // 'app' means append to end of file
    if (logFile.is_open()) {
        logFile << "[EVENT:" << eventType << "] " << message << std::endl;
    }
}

int main() {
    std::ifstream file(CONFIG_FILE_PATH.data());
    
    if (!file.is_open()) {
        std::cerr << "Error: Could not find config.txt. Did Python run successfully?" << std::endl;
        return 1;
    }

    int port;
    std::string name;

    // Reading the clean data exported by your Python script
    if (file >> port >> name) {
        // Create our Immutable Config Object
        Config myConfig(port, name);

        std::cout << "--- C++ Fortress Active ---" << std::endl;
        std::cout << "System running on port: " << myConfig.getPort() << std::endl;
        std::cout << "Admin Name: " << myConfig.getName() << std::endl;

        // simulate some log events
        logEvent("LOAD", "Status:Success Port:8080");

        // 2. Simulate an access
        std::string name = myConfig.getName();
        logEvent("ACCESS", "Source:Getter");

        // 3. Simulate a "Spike" (The bad behavior we'll detect later)
        logEvent("COPY", "Status:Warning Type:TemporaryObject");
    }

    return 0;
}