#include <profile.hpp>
#include <cstring> // For strlen and strcpy

Profile::Profile(const char* b, int a) : age(a){
    bio = new char[strlen(b) + 1]; // Allocate memory for the bio
    strcpy(bio, b); // Copy the bio content
}

Profile::~Profile() {
    delete[] bio; // Clean up the allocated memory
}

Profile::Profile(const Profile& other) : age(other.age) {
    bio = new char[strlen(other.bio) + 1]; // Allocate new memory
    strcpy(bio, other.bio); // Copy the content
}

Profile& Profile::operator=(const Profile& other) {
    if (this != &other) {
        delete[] bio; // Clean up the existing memory

        age = other.age;
        bio = new char[strlen(other.bio) + 1]; // Allocate new memory
        strcpy(bio, other.bio); // Copy the content
    }
    return *this;
}
