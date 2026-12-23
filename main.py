"""A tiny last-words monologue from a phone clinging to 3% battery."""

from dataclasses import dataclass


@dataclass(frozen=True)
class BatteryConfession:
    percent: int
    mood: str
    farewell: str

    def deliver(self) -> str:
        line = (
            f"At {self.percent}%, my phone switched to {self.mood} mode: "
            f"{self.farewell}"
        )
        if "\n" in line or len(line) > 160:
            raise ValueError("The farewell must fit on one short line.")
        return line


def main() -> None:
    confession = BatteryConfession(
        percent=3,
        mood="last-words",
        farewell="tell my charger I loved it, and my photos they were brave.",
    )
    print(confession.deliver())


if __name__ == "__main__":
    main()
