import great_expectations as gx
context = gx.get_context(context_root_dir='./data/gx/')
context.build_data_docs()
context.open_data_docs()