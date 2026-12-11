# CN Lab: NS2 Experiments

## Step 1: Get the code (exam day)

```bash
git clone https://github.com/nysa2406/nysa.git
cd nysa
ls
```

## Step 2: Install (only once)

```bash
sudo apt update
sudo apt install ns2 nam gedit -y
```

## Step 3: Run an experiment

### Experiment 5: Wired topology
```bash
cd ~/nysa/exp05-ns2-wired
ns wired.tcl
nam out.nam
```

### Stop and Wait
```bash
cd ~/nysa/stop-and-wait
ns stopwait.tcl
head -30 sw.tr
nam sw.nam
```

### Sliding Window
```bash
cd ~/nysa/sliding-window
ns slidingwindow.tcl
head -30 slide.tr
nam slide.nam
```

### Go-Back-N
```bash
cd ~/nysa/go-back-n
ns gobackn.tcl
grep "^d" gbn.tr | head -20
nam gbn.nam
```

### Selective Repeat
```bash
cd ~/nysa/selective-repeat
ns selectiverepeat.tcl
grep "^d" sr.tr | head -20
nam sr.nam
```

## Step 4: Write a new file in gedit

1. Run `gedit &`
2. Paste the code and click **Save** with a name like `test.tcl`.
3. Run:
```bash
cd ~/nysa
ns test.tcl
```

## Notes

- Topology: n0 and n1 are senders, n2 and n3 are routers, n4 and n5 are receivers.
- Stop and Wait uses window 1, Sliding Window uses window 8, Go-Back-N uses TCP Tahoe, and Selective Repeat uses TCP Sack.
- Lines starting with `d` in the `.tr` file are dropped packets.
## Step 4: Write a new file

```bash
nano ~/nysa/test.tcl
```
Paste the code, then press Ctrl+O, Enter, Ctrl+X. Then run:
```bash
cd ~/nysa
ns test.tcl
```
