import sys
import logging
logging.basicConfig(level=logging.DEBUG, format='%(message)s')

print("=== Testing cupy import ===")
try:
    import cupy
    print(f"✓ cupy imported successfully: {cupy.__version__}")
except Exception as e:
    print(f"✗ cupy import failed: {e}")
    sys.exit(1)

print("\n=== Testing spikingjelly.clock_driven.neuron import ===")
try:
    from spikingjelly.clock_driven import neuron
    print("✓ neuron module imported")
    print(f"  neuron.cupy = {neuron.cupy}")
    print(f"  neuron.neuron_kernel = {neuron.neuron_kernel}")
    print(f"  neuron.cu_kernel_opt = {neuron.cu_kernel_opt}")
except Exception as e:
    print(f"✗ neuron import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n=== Testing check_backend ===")
try:
    from spikingjelly.clock_driven.neuron import check_backend
    check_backend('cupy')
    print("✓ CuPy backend check passed!")
except Exception as e:
    print(f"✗ Backend check failed: {e}")
    sys.exit(1)
