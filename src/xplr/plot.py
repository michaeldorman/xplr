def plot(x, edgecolor='red', color='#FFC0CB80', cmap='Spectral', layer=0, **kwargs):
    """
    Plots an object.

    Args:
        x: The object to plot
        edgecolor: Edge color (passed to plots of shapely and GeoSeries)
        color: Color (passed to plots of shapely and GeoSeries)
        cmap: Color map (passed to plots of 2d/3d ndarray and GeoDataFrame)
        layer: Layer to plot (passed to plots of 3d ndarray)
        *args: Positional arguments passed to plotting function
        **kwargs: Keyword arguments passed to plotting function
 
    Returns:
        None
    """
    import matplotlib.pyplot as plt
    plt.ion()
    import shapely
    import pandas as pd
    import geopandas as gpd
    import numpy as np
    import rasterio.plot
    # GeoDataFrame
    if isinstance(x, gpd.GeoDataFrame):
        if 'column' not in kwargs:
            cols = [i for i in x.columns if i != 'geometry']
            column = cols[0]
        x.plot(column=column, cmap=cmap, legend=True, **kwargs)
        return
    # GeoSeries
    if isinstance(x, gpd.GeoSeries):
        x.plot(edgecolor=edgecolor, color=color, **kwargs)
        return
    # shapely
    if isinstance(x, shapely.geometry.base.BaseGeometry):
        gpd.GeoSeries(x).plot(edgecolor=edgecolor, color=color, **kwargs)
        return
    # DataFrame
    if isinstance(x, pd.DataFrame):
        x.plot(marker='o', markerfacecolor='none', **kwargs)
        return
    # Series
    if isinstance(x, pd.Series):
        x.plot(marker='o', markerfacecolor='none', **kwargs)
        return
    # Array 1d
    if isinstance(x, np.ndarray) and x.ndim == 1:
        pd.Series(x).plot(marker='o', markerfacecolor='none', **kwargs)
        return
    # Array 2d
    if isinstance(x, np.ndarray) and x.ndim == 2:
        fig, ax = plt.subplots()
        im = ax.imshow(x, cmap=cmap, **kwargs)
        cbar = fig.colorbar(im, ax=ax)
        return
    # Array 3d
    if isinstance(x, np.ndarray) and x.ndim == 3:
        fig, ax = plt.subplots()
        im = ax.imshow(x[layer], cmap=cmap, **kwargs)
        cbar = fig.colorbar(im, ax=ax)
        return


