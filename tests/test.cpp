#include "SubgTemperature.h"

int main()
{
    using devices::subg::Temperature;
    constexpr std::string_view frame("\x01\x02T\xff\x83", 5);
    return Temperature(2, frame) != -125 || Temperature(3, frame) || Temperature(2, frame.substr(1)) ||
        Temperature(2, "\x01\x02T\x7f\xff") || Temperature(2, "\x01\x02X\xff\xff");
}
