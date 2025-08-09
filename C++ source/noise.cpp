#include <iostream>
#include <cmath>
#include <vector>
#include <cstdlib>
#include <random>
#include <algorithm>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

namespace py = pybind11;

inline float fade(float t)
{
    return t * t * t * (t * (t * 6 - 15) + 10);
}

inline float lerp(float a, float b, float t)
{
    return a + t * (b - a);
}

inline float grad(int hash, float x, float y)
{
    int h = hash & 15;
    float u = h < 8 ? x : y;
    float v = h < 4 ? y : (h == 12 || h == 14 ? x : 0.0f);
    return ((h & 1) ? -u : u) + ((h & 2) ? -2.0f * v : 2.0f * v);
}

float perlin(float x, float y, const std::vector<int> &p)
{
    int X = static_cast<int>(std::floor(x)) & 255;
    int Y = static_cast<int>(std::floor(y)) & 255;

    float xf = x - std::floor(x);
    float yf = y - std::floor(y);

    float u = fade(xf);
    float v = fade(yf);

    int aa = p[p[X] + Y];
    int ab = p[p[X] + Y + 1];
    int ba = p[p[X + 1] + Y];
    int bb = p[p[X + 1] + Y + 1];

    float x1 = lerp(grad(aa, xf, yf), grad(ba, xf - 1, yf), u);
    float x2 = lerp(grad(ab, xf, yf - 1), grad(bb, xf - 1, yf - 1), u);

    return lerp(x1, x2, v);
}

float fbm(float x, float y, const std::vector<int> &p, int octaves = 7, float persistence = 0.5f, float scale = 1.0f)
{
    float amplitude = 1.0f;
    float frequency = 1.0f;
    float sum = 0.0f;
    float max = 0.0f;

    for (int i = 0; i < octaves; ++i)
    {
        sum += amplitude * perlin(x * frequency * scale, y * frequency * scale, p);
        max += amplitude;
        amplitude *= persistence;
        frequency *= 2.0f;
    }
    return sum / max;
}

std::vector<int> generate_permutation(unsigned int seed = 0)
{
    std::vector<int> p(256);

    for (int i = 0; i < 256; ++i)
    {
        p[i] = i;
    }

    std::mt19937 g(seed ? seed : std::random_device{}());

    std::shuffle(p.begin(), p.end(), g);

    p.insert(p.end(), p.begin(), p.end());

    return p;
}

float get_height(float x, float y, const std::vector<int> &permutation, float scale = 1.0f)
{
    return perlin(x, y, permutation) * scale;
}

float get_fbm_height(float x, float y, const std::vector<int> &permutation, int octaves = 7, float persistence = 0.5f, float scale = 1.0f)
{
    return fbm(x, y, permutation, octaves, persistence, scale);
}

PYBIND11_MODULE(noise, m)
{
    m.def("generate_permutation", &generate_permutation, py::arg("seed") = 132, "Generate a permutation table (optionally seeded)");
    m.def("get_height", &get_height, py::arg("x"), py::arg("y"), py::arg("permutation"), py::arg("scale") = 1.0f, "Get the height from Perlin noise");
    m.def("get_fbm_height", &get_fbm_height, py::arg("x"), py::arg("y"), py::arg("permutation"),
          py::arg("octaves") = 7, py::arg("persistence") = 0.5f, py::arg("scale") = 1.0f,
          "Get the height from fractal Brownian motion (fBm) noise");
}
