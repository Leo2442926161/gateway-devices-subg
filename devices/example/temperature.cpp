// @value temperature "Temperature" centi_celsius
// @case "010254ff83" -125
// @case "010258ff83" null
// @case "" null

#include "DeviceSamples.h"
#include "SubgTemperature.h"

namespace subg_samples::example::temperature {

std::optional<int32_t> Decode(std::string_view frame)
{
    return devices::subg::Temperature(2, frame);
}

} // namespace subg_samples::example::temperature
