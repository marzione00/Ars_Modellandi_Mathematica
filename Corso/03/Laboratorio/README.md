# Module 03 · Fishing quotas, oscillations and seedling counts

Open the [laboratory](../index.html#laboratory) in a browser. Each experiment uses a closed formula. Run `python3 Laboratorio/oscillations.py` from the module directory to reproduce the [reference output](results.txt). The [program](oscillations.py) uses the Python standard library. Run it with assertions enabled to check the results.

## 1. Depletion under a fixed catch

Set the starting stock to 199, 200 and 201 in turn. Predict the sign of the initial slope in each case. Change the observation date before comparing the three stocks. For positive stocks the fixed-quota net rate is $0.001(N-200)(400-N)$ fish per year. At 200 the slope vanishes. A reading of 200 ± 1 permits initial decline, equilibrium and growth.

Compare the two surveys in the lecture. A lake with 150 fish empties after $5\log(5/2)$ years. A stock of 250 first reaches 350 after $5\log 9$ years. After depletion the stock, net rate and catch all stay zero. In the table, compare a fixed annual catch of 80 with removal at a rate of 0.32 per year. Both remove 80 at a stock of 250. At 150 fish the proportional catch is 48. With that rule the stock initially grows by 19.5 fish per year.

### Comparing the two policies at year five

The survey controls keep the start fixed at 250 fish. For a reading of 280 ± 10, the proportional forecast of about 271.9525 is compatible. The fixed-quota forecast of about 295.0734 is outside the interval. Use `assess_survey(284, 12)` and `assess_survey(284, 13)` to test the lower endpoint. Rounding the forecasts to integers before the test changes the first answer.

## 2. Position, velocity and energy

Choose **Ten periods**. At $t=10\pi$ the drives with angular frequencies 1.8 and 2 give the same displacement. Their velocities are 0 and $5\pi$. Compute the energy of each motion from $E=v^2/2+2x^2$. Switch to **Short record** and consider how readily two close frequencies can be distinguished.

For W06 select **Half period** and then **W06 · 3π/4**. In the resonant row, the first reading has zero displacement and velocity $-\pi/4$. The shifted reading at $3\pi/4$ has displacement $-3\pi/16$. The time slider counts natural periods of length $\pi$ for both drives. Select **Ten periods + π/4** to repeat the comparison a quarter of a natural period after the common zero. At resonance the next position is $41\pi/16$.

For the numerical check, compare 1.999999999 with 2. The program evaluates the difference of two cosines as a product of sines and uses $\operatorname{sinc}(0)=1$. The check includes the energy balance $E'=v\cos(\nu t)$.

## 3. Frequency of the maximum steady displacement

Start with damping parameter $\gamma=1$. The undamped, free damped and peak driving frequencies are $2$, $\sqrt{3}$ and $\sqrt{2}$. Raise the damping parameter to 1.6. A free oscillation is still possible, but the largest steady displacement occurs under a constant load. At 2 the free characteristic roots coincide. The program compares the analytic peak with 4,001 frequencies for each of six damping values.

## 4. Monthly arrivals and exits in a seedling cohort

Slides 57–60 use years for hatchlings and months for seeds. Adult numbers peak when $A=2J$. For seedlings vary the loss rate $0.4+\delta$ with the input fixed at $300e^{-0.4t}$. Compare `seedling_peak(0)` with `seedling_peak(0.2)` and check the arrival and loss rates at both times. The first case gives about 276 seedlings at 2.5 months, the second about 222 at 2.03 months. The browser shows the two flows at each maximum. At zero loss the count increases towards 750. The program returns infinity for the peak time in this case.
