cmake_minimum_required(VERSION 3.10)
project(pokeemerald C)

# Set C standard
set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

# Add include directories
include_directories(
    ${CMAKE_SOURCE_DIR}/include
    ${CMAKE_SOURCE_DIR}/tools/agbcc/include
    ${CMAKE_SOURCE_DIR}/tools/agbcc
)

# Find required packages
find_package(Python3 COMPONENTS Interpreter REQUIRED)

# Add executable
add_custom_target(
    pokeemerald.gba ALL
    COMMAND ${CMAKE_COMMAND} -E echo "Building pokeemerald.gba..."
    COMMAND make -j$(nproc)
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Building pokeemerald.gba"
)

# Add clean target
add_custom_target(
    clean_all
    COMMAND make clean
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Cleaning build files"
)

# Add run target
add_custom_target(
    run
    DEPENDS pokeemerald.gba
    COMMAND mgba pokeemerald.gba
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Running pokeemerald in mGBA"
)

# Add run target with mGBA GDB stub enabled (default port 2345)
add_custom_target(
    run_debug
    DEPENDS pokeemerald.gba
    COMMAND mgba -g pokeemerald.gba
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Running pokeemerald in mGBA with GDB stub (port 2345)"
)
