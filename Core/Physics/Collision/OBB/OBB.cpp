#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <glm/glm.hpp>
#include <glm/gtc/matrix_transform.hpp>
#include <glm/gtc/type_ptr.hpp>
#include <cmath>
#include <vector>

namespace py = pybind11;

class OBB
{
public:
    OBB(glm::vec3 center, glm::vec3 rotation = glm::vec3(0, 0, 0),
        glm::vec3 half_extents = glm::vec3(1, 1, 1), glm::vec3 scale = glm::vec3(1, 1, 1))
        : center(center), rotation(rotation), half_extents(half_extents), scale(scale) {}

    std::vector<glm::vec3> corners() const
    {
        glm::vec3 scaled = half_extents * scale;

        glm::mat4 rotMatrix = glm::rotate(glm::mat4(1.0f), glm::radians(rotation.x), glm::vec3(1, 0, 0));
        rotMatrix = glm::rotate(rotMatrix, glm::radians(rotation.y), glm::vec3(0, 1, 0));
        rotMatrix = glm::rotate(rotMatrix, glm::radians(rotation.z), glm::vec3(0, 0, 1));

        std::vector<glm::vec3> corners;

        for (int x = -1; x <= 1; x += 2)
        {
            for (int y = -1; y <= 1; y += 2)
            {
                for (int z = -1; z <= 1; z += 2)
                {
                    glm::vec3 local(x * scaled.x, y * scaled.y, z * scaled.z);
                    glm::vec3 world = glm::vec3(rotMatrix * glm::vec4(local, 1.0f));
                    corners.push_back(center + world);
                }
            }
        }

        return corners;
    }

    std::vector<glm::vec3> get_axes() const
    {
        glm::mat4 rotMatrix = glm::rotate(glm::mat4(1.0f), glm::radians(rotation.x), glm::vec3(1, 0, 0));
        rotMatrix = glm::rotate(rotMatrix, glm::radians(rotation.y), glm::vec3(0, 1, 0));
        rotMatrix = glm::rotate(rotMatrix, glm::radians(rotation.z), glm::vec3(0, 0, 1));

        glm::vec3 x_axis = glm::vec3(rotMatrix * glm::vec4(1, 0, 0, 0)) * half_extents.x * scale.x;
        glm::vec3 y_axis = glm::vec3(rotMatrix * glm::vec4(0, 1, 0, 0)) * half_extents.y * scale.y;
        glm::vec3 z_axis = glm::vec3(rotMatrix * glm::vec4(0, 0, 1, 0)) * half_extents.z * scale.z;

        return {x_axis, y_axis, z_axis};
    }

    static bool is_separating_axis(const glm::vec3 &axis, const std::vector<glm::vec3> &corners1, const std::vector<glm::vec3> &corners2)
    {
        if (glm::length(axis) < 1e-6f)
        {
            return false;
        }

        glm::vec3 normalized_axis = glm::normalize(axis);

        std::vector<float> proj1, proj2;
        for (const auto &corner : corners1)
        {
            proj1.push_back(glm::dot(corner, normalized_axis));
        }
        for (const auto &corner : corners2)
        {
            proj2.push_back(glm::dot(corner, normalized_axis));
        }

        float min1 = *std::min_element(proj1.begin(), proj1.end());
        float max1 = *std::max_element(proj1.begin(), proj1.end());
        float min2 = *std::min_element(proj2.begin(), proj2.end());
        float max2 = *std::max_element(proj2.begin(), proj2.end());

        return max1 < min2 || max2 < min1;
    }

    static bool check_collision(const OBB &obb1, const OBB &obb2)
    {
        auto axes1 = obb1.get_axes();
        auto axes2 = obb2.get_axes();

        auto corners1 = obb1.corners();
        auto corners2 = obb2.corners();

        std::vector<glm::vec3> axes = axes1;
        axes.insert(axes.end(), axes2.begin(), axes2.end());

        for (const auto &a : axes1)
        {
            for (const auto &b : axes2)
            {
                glm::vec3 cross = glm::cross(a, b);
                if (glm::length(cross) > 1e-6f)
                {
                    axes.push_back(glm::normalize(cross));
                }
            }
        }

        for (const auto &axis : axes)
        {
            if (is_separating_axis(axis, corners1, corners2))
            {
                return false;
            }
        }

        return true;
    }

private:
    glm::vec3 center;
    glm::vec3 rotation;
    glm::vec3 half_extents;
    glm::vec3 scale;
};

PYBIND11_MODULE(obb, m)
{
    // Bind glm::vec3
    py::class_<glm::vec3>(m, "vec3")
        .def(py::init<float, float, float>())
        .def("x", &glm::vec3::x)
        .def("y", &glm::vec3::y)
        .def("z", &glm::vec3::z)
        .def("__getitem__", [](const glm::vec3 &v, size_t i) {
            if (i == 0) return v.x;
            else if (i == 1) return v.y;
            else if (i == 2) return v.z;
            throw std::out_of_range("index out of range");
        })
        .def("__setitem__", [](glm::vec3 &v, size_t i, float value) {
            if (i == 0) v.x = value;
            else if (i == 1) v.y = value;
            else if (i == 2) v.z = value;
            else throw std::out_of_range("index out of range");
        })
        .def("__repr__", [](const glm::vec3 &v) {
            return "<glm.vec3(" + std::to_string(v.x) + ", " + std::to_string(v.y) + ", " + std::to_string(v.z) + ")>";
        });

    // Bind the OBB class
    py::class_<OBB>(m, "OBB")
        .def(py::init<glm::vec3, glm::vec3, glm::vec3, glm::vec3>())
        .def("corners", &OBB::corners)
        .def("get_axes", &OBB::get_axes)
        .def_static("is_separating_axis", &OBB::is_separating_axis)
        .def_static("check_collision", &OBB::check_collision);
}

