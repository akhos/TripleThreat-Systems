#ifndef PROFILE_HPP
#define PROFILE_HPP

class Profile {
private:
    char* bio; // Raw pointer to heap memory (This is the "Resource")
    int age;

public:
    // 1. Constructor
    Profile(const char* b, int a);

    // 2. The Rule of Three (The Heart of Week 3)
    ~Profile();                          // DESTRUCTOR: Cleans up memory
    Profile(const Profile& other);       // COPY CONSTRUCTOR: Allocates NEW memory
    Profile& operator=(const Profile& other); // COPY ASSIGNMENT: Cleans old, allocates new

    // Helper for your Python Monitor to see
    void display() const;
    const char* getBio() const { return bio; }
};

#endif // PROFILE_HPP