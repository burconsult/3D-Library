// Diffuse hemisphere integral in a right-handed frame with normal (0,0,1).
// The midpoint grid removes random noise for comparison with a renderer.
#include <cmath>
#include <iomanip>
#include <iostream>

constexpr double pi = 3.14159265358979323846;
constexpr double reflectance = 0.6;

struct Field {
    const char* name;
    double (*incoming)(double x, double z);
    double expected_over_pi;
};

double irradiance(const Field& field, bool cosine_weighted) {
    constexpr int rings = 4096;
    constexpr int sectors = 16;
    double sum = 0;
    for (int i = 0; i < rings; ++i) {
        const double u = (i + 0.5) / rings;
        const double z = cosine_weighted ? std::sqrt(u) : u;
        const double pdf = cosine_weighted ? z / pi : 1 / (2 * pi);
        const double radius = std::sqrt(1 - z * z);
        for (int j = 0; j < sectors; ++j) {
            const double phi = 2 * pi * (j + 0.5) / sectors;
            const double x = radius * std::cos(phi);
            sum += field.incoming(x, z) * z / pdf;
        }
    }
    return sum / (rings * sectors);
}

int main() {
    const Field fields[] = {
        {"unit", [](double, double) { return 1.0; }, 1.0},
        {"zenith", [](double, double z) { return z; }, 2.0 / 3.0},
        {"side", [](double x, double) { return x * x; }, 0.25},
        {"sky_cap", [](double, double z) { return z >= 0.5 ? 1.0 : 0.0; }, 0.75},
    };

    bool passed = true;
    std::cout << std::fixed << std::setprecision(8)
              << "field  E_uniform  E_cosine  E_exact  E_exact/pi  Lo_exact(rho=0.6)\n";
    for (const auto& field : fields) {
        const double uniform = irradiance(field, false);
        const double cosine = irradiance(field, true);
        const double exact = pi * field.expected_over_pi;
        std::cout << field.name << "  " << uniform << "  " << cosine << "  " << exact
                  << "  " << field.expected_over_pi << "  "
                  << reflectance * field.expected_over_pi << '\n';
        if (!(std::abs(uniform - exact) < 1e-6 && std::abs(cosine - exact) < 1e-6)) {
            std::cerr << "Irradiance mismatch for " << field.name << '\n';
            passed = false;
        }
    }
    return passed ? 0 : 1;
}
