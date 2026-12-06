#include <stdint.h>
#include <stdlib.h>

typedef struct {
    float x;
    float y;
    float radius;
} Point;

static Point g_latest;

__attribute__((export_name("set_player")))
void set_player(float x, float y, float radius) {
    g_latest.x = x;
    g_latest.y = y;
    g_latest.radius = radius;
}

__attribute__((export_name("get_x")))
float get_x(void) {
    return g_latest.x;
}

__attribute__((export_name("get_y")))
float get_y(void) {
    return g_latest.y;
}

__attribute__((export_name("get_radius")))
float get_radius(void) {
    return g_latest.radius;
}
