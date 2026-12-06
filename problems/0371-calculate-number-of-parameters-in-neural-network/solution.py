def calculate_parameters(layers: list[dict]) -> int:
    total_params = 0

    for layer in layers:
        layer_type = layer['type']
        use_bias = layer.get('bias', True)

        if layer_type == 'dense':
            weights = layer['input_size'] * layer['output_size']
            bias = layer['output_size'] if use_bias else 0
            total_params += weights + bias
        elif layer_type == 'conv2d':
            k = layer['kernel_size']
            weights = layer['in_channels'] * layer['out_channels'] * k * k
            bias = layer['out_channels'] if use_bias else 0
            total_params += weights + bias
        
    return total_params