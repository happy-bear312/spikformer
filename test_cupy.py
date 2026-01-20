from spikingjelly.clock_driven.neuron import check_backend
check_backend('cupy')
print('✓ CuPy backend check passed!')
