#include "DeviceSamples.h"
#include "SubgTemperature.h"

namespace subg_samples::example::temperature {

std::optional<int32_t> Decode(std::string_view frame)
{
    return devices::subg::Temperature(2, frame);
}

} // namespace subg_samples::example::temperature
