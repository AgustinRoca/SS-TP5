import os
import matplotlib.pyplot as plt
import numpy as np

EXPERIMENT_DATA_PATH = os.path.join("..","data","experiment", "experimentCD.txt")

def parse(path):
    file = open(path, "r")
    line = file.readline().strip().split("-")
    dt = float(line[1])
    xs = []
    ys = []
    rs = []
    ds = []
    ns = []

    while line:
        line = file.readline()
        title = line.strip().split("-")
        d = float(title[0])
        ds.append(d)
        n = int(title[1])
        ns.append(n)
        line = file.readline()
        x_sim = []
        y_sim = []
        r_sim = []
        while line!="\n" and line!='':
            temp = line.strip().split(" ")
            x = []
            y = []
            r = []
            for j in temp:
                aux = j.strip().split("-")
                x.append(float(aux[0]))
                y.append(int(aux[1]))
                r.append(float(aux[2]))
            x_sim.append(x)
            y_sim.append(y)
            r_sim.append(r)
            line = file.readline()
        xs.append(x_sim)
        ys.append(y_sim)
        rs.append(r_sim)
    
    return dt, xs, ys, rs, ds, ns


def max_time(times):
    max_t = 0
    for iteration in times:
        for t in iteration:
            last_time = t[-1]
            if last_time > max_t:
                max_t = last_time
    return np.ceil(max_t)

def egressed_at(x, y, seconds):
    # Pedestrians that had left by each of the given times (last sample at or before it)
    indexes = np.searchsorted(x, np.asarray(seconds) + 1e-9, side='right') - 1
    return np.asarray(y)[np.clip(indexes, 0, None)]


def flow_per_second(x, y, seconds):
    # Pedestrians that left during (second - time_step, second]
    return egressed_at(x, y, seconds) - egressed_at(x, y, np.asarray(seconds) - time_step)


dt, xs, ys, rs, ds, ns = parse(EXPERIMENT_DATA_PATH)
time_step = 1
# Steady flow: only the seconds between STEADY_START and STEADY_END of the pedestrians having left, so the start-up and
# the last pedestrians are left out. Each run ends when its room is empty, so a fixed time window would not fit them all.
STEADY_START = 0.2
STEADY_END = 0.8

caudales = []
errores = []
for nd_number, (same_nd_x, same_nd_y) in enumerate(zip(xs, ys)):
    print(nd_number)
    flows = []
    for x, y in zip(same_nd_x, same_nd_y):
        y = np.asarray(y)
        steady_start = x[np.argmax(y >= STEADY_START * ns[nd_number])]
        steady_end = x[np.argmax(y >= STEADY_END * ns[nd_number])]
        seconds = np.arange(np.ceil(steady_start) + time_step, np.floor(steady_end) + 0.01, time_step)
        flows.extend(flow_per_second(x, y, seconds))
    caudales.append(np.mean(flows) / time_step)
    errores.append(np.std(flows) / time_step)

# Runs have different lengths, so flatten before averaging
avg_r = np.mean([r for same_nd_r in rs for realization_r in same_nd_r for r in realization_r])

plt.scatter(ds, caudales)
plt.errorbar(ds, caudales, yerr=errores, ecolor='gray', capsize=2)
plt.xticks(np.arange(min(ds), max(ds) + 0.1, 0.6), fontsize=16)
plt.yticks(np.arange(0, max(caudales) + 1, 1), fontsize=16)
plt.xlabel('Tamaño de salida (m)', fontsize=18)
plt.ylabel('Caudal (1/s)', fontsize=16)
plt.gcf().set_size_inches(16, 12)
plt.show()


precision = 0.001
Bs = np.arange(0, 2, precision)
c = 0.5
erroresB = []
minError = -1
minB = 0
for B in Bs:
    accum = 0
    for y, d, n in zip(caudales, ds, ns):
        accum += (y - (B*(d-c*avg_r) ** 1.5)) ** 2
    erroresB.append(accum)
    if minError == -1 or accum < minError:
        minError = accum
        minB = B

print("B:", minB)
print("Error minimo:", minError)

plt.plot(Bs, erroresB)
plt.scatter([minB], [minError])
plt.annotate("({:.3f}, {:.3f})".format(minB, minError), (minB, minError + 4),
             horizontalalignment='center', verticalalignment='top', fontsize=16)

plt.xlabel('B', fontsize=18)
plt.ylabel('Error', fontsize=16)
plt.gcf().set_size_inches(16,12)
plt.xticks(fontsize=14)
plt.yticks(fontsize=14)
plt.show()

adjusted_caudal = []
interest_points = []

ds_2 = np.arange(1.2, 3.0, 0.6 / 100)
for d in ds_2:
    adjusted_caudal.append(minB * ((d - c * avg_r) ** 1.5))

for d in ds:
    interest_points.append(minB * ((d-c*avg_r) ** 1.5))

# Flow over time of the first run of each size, every 5 s until the longest run ends
times_2 = np.arange(time_step, max_time(xs) + 0.01, 5)
y_test = [flow_per_second(same_nd_x[0], same_nd_y[0], times_2) / time_step for same_nd_x, same_nd_y in zip(xs, ys)]

for i in range(len(y_test)):
    plt.plot(times_2, y_test[i], label=f"N={ns[i]} d={ds[i]}", linewidth=2)
    plt.scatter(times_2, y_test[i])
    plt.xlabel('Tiempo (s)', fontsize=18)
    plt.ylabel('Caudal (1/s)', fontsize=16)
    plt.legend(fontsize=16)
    plt.gcf().set_size_inches(16,12)
    plt.show()

plt.scatter(ds, caudales)
plt.errorbar(ds, caudales, yerr=errores, ecolor='gray', capsize=2, label='Valores medidos')
plt.scatter(ds, interest_points)
plt.plot(ds_2, adjusted_caudal, label='Ley de Beverloo')
plt.xticks(np.arange(min(ds), max(ds) + 0.1, 0.6), fontsize=14)
plt.yticks(np.arange(0, max(caudales) + 1, 1), fontsize=14)
plt.xlabel('Tamaño de salida (m)', fontsize=18)
plt.ylabel('Caudal (1/s)', fontsize=16)
plt.gcf().set_size_inches(16,12)
plt.legend(fontsize=16)
plt.show()
