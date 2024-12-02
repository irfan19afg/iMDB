/**
 * @todo
 * this will be a page that will display a list of albums
 */
import React from 'react';
import { Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { Spinner, Alert, Container, Row, Col, Card } from 'react-bootstrap';

const fetchAlbums = async () => {
    const response = await fetch('http://127.0.0.1:8000/api/albums/');
    if (!response.ok) {
      throw new Error('Failed to fetch albums');
    }
    const data = await response.json();
    console.log('Fetched albums:', data); // Debug log
    return data;
  };
  

function Home() {
    const { data, isLoading, error } = useQuery({
        queryKey: ['albums'],
        queryFn: fetchAlbums,
      });
      

    if (isLoading) return <Spinner animation="border" />;
    if (error) return <Alert variant="danger">Error fetching albums: {error.message}</Alert>;

    return (
        <Container>
            <h1>Albums</h1>
            <Row>
                {data.map(album => (
                    <Col key={album.id} md={4}>
                        <Card className="mb-4">
                            <Card.Img variant="top" src={album.cover_image || '/no_cover.jpg'} alt={album.title} />
                            <Card.Body>
                                <Card.Title>
                                    <Link to={`/albums/${album.id}`}>{album.title}</Link>
                                </Card.Title>
                                <Card.Text>
                                    <strong>Artist:</strong> {album.artist} <br />
                                    <strong>Release Year:</strong> {album.release_date.split('-')[0]} <br />
                                    {album.description}
                                </Card.Text>
                            </Card.Body>
                        </Card>
                    </Col>
                ))}
            </Row>
        </Container>
    );
}

export default Home;

