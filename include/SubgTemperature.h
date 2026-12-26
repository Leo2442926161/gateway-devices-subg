#pragma once

#include <cstdint>
#include <optional>
#include <string_view>

namespace devices::subg {

// Synthetic payload for a radio module that has already verified frame integrity.
inline std::optional<int32_t> Temperature(uint8_t sensor, std::string_view payload)
{
    if (!sensor || payload.size() != 5 || payload[0] != 1 || static_cast<uint8_t>(payload[1]) != sensor || payload[2] != 'T')
    {
        return std::nullopt;
    }
    const int32_t raw = (static_cast<uint8_t>(payload[3]) << 8) | static_cast<uint8_t>(payload[4]);
    const int32_t value = raw >= 32768 ? raw - 65536 : raw;
    if (value < -4000 || value > 12500)
    {
        return std::nullopt;
    }
    return value;
}

} // namespace devices::subg
