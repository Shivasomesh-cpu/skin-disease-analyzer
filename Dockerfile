# Use the official PyTorch image with CUDA support
FROM pytorch/pytorch:2.1.0-cuda12.1-cudnn8-runtime

# Set working directory
WORKDIR /workspace

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy the requirements file
COPY requirements.txt .

# Install Python dependencies, including jupyterlab
RUN pip install --no-cache-dir -r requirements.txt jupyterlab

# Copy the rest of the project files
COPY . .

# Expose JupyterLab port
EXPOSE 8888

# Set environment variables so Jupyter runs without token (useful for local docker)
ENV JUPYTER_ENABLE_LAB=yes
ENV JUPYTER_TOKEN=""

# Run setup_dataset and then start JupyterLab
# Note: Kaggle API requires kaggle.json to be mounted into /root/.kaggle/
CMD ["sh", "-c", "python setup_dataset.py && jupyter lab --ip=0.0.0.0 --port=8888 --no-browser --allow-root"]
