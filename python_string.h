#ifndef PYTHON_STRING_H
#define PYTHON_STRING_H

typedef struct {
    PyObject_HEAD           
    char* data;             
    size_t length;         
    size_t capacity;        
} PythonStringObject;

#endif